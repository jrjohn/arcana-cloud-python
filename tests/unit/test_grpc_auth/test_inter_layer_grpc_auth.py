"""
Inter-layer gRPC authentication: the repository/service gRPC servers only answer
callers that present GRPC_SHARED_SECRET in the x-internal-auth metadata.
"""
import contextlib
from concurrent import futures
from unittest.mock import MagicMock, patch

import grpc
import pytest

from app.grpc_protos import (
    common_pb2,
    repository_service_pb2,
    repository_service_pb2_grpc,
    user_service_pb2_grpc,
)
from app.grpc_protos.inter_layer_auth import (
    INTER_LAYER_AUTH_HEADER,
    InterLayerAuthServerInterceptor,
    InterLayerSecretError,
    authenticated_channel,
    is_valid_inter_layer_credential,
    load_inter_layer_secret,
)
from app.grpc_protos.servers.repository_service_server import RepositoryServiceServicer
from app.grpc_protos.servers.user_service_server import UserServiceServicer

SECRET = 's' * 40
WRONG = 'w' * 40


class _FakeApp:
    def app_context(self):
        return contextlib.nullcontext()


@pytest.fixture
def repo_server():
    """Real gRPC repository server with the auth interceptor, backed by a mock repository."""
    servicer = RepositoryServiceServicer(_FakeApp())
    repo = MagicMock()
    repo.getById.return_value = MagicMock()
    repo.delete.return_value = True
    servicer.user_repository = repo
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=2),
        interceptors=[InterLayerAuthServerInterceptor(SECRET)],
    )
    repository_service_pb2_grpc.add_RepositoryServiceServicer_to_server(servicer, server)
    port = server.add_insecure_port('127.0.0.1:0')
    server.start()
    channel = grpc.insecure_channel(f'127.0.0.1:{port}')
    yield channel, repo
    channel.close()
    server.stop(0)


class TestSecretLoading:
    def test_missing_secret_refuses(self):
        with pytest.raises(InterLayerSecretError):
            load_inter_layer_secret({})

    def test_short_secret_refuses(self):
        with pytest.raises(InterLayerSecretError):
            load_inter_layer_secret({'GRPC_SHARED_SECRET': 'x' * 31})

    def test_valid_secret_loads(self):
        assert load_inter_layer_secret({'GRPC_SHARED_SECRET': SECRET}) == SECRET

    def test_credential_comparison(self):
        assert is_valid_inter_layer_credential(SECRET, SECRET)
        assert not is_valid_inter_layer_credential(WRONG, SECRET)
        assert not is_valid_inter_layer_credential('', SECRET)
        assert not is_valid_inter_layer_credential(None, SECRET)


class TestRepositoryServerAuth:
    def test_delete_without_credential_is_unauthenticated(self, repo_server):
        channel, repo = repo_server
        stub = repository_service_pb2_grpc.RepositoryServiceStub(channel)
        with pytest.raises(grpc.RpcError) as exc:
            stub.DeleteUser(repository_service_pb2.DeleteUserRepositoryRequest(user_id=1))
        assert exc.value.code() == grpc.StatusCode.UNAUTHENTICATED
        repo.delete.assert_not_called()

    def test_update_with_wrong_credential_is_unauthenticated(self, repo_server):
        channel, repo = repo_server
        stub = repository_service_pb2_grpc.RepositoryServiceStub(channel)
        with pytest.raises(grpc.RpcError) as exc:
            stub.UpdateUser(
                repository_service_pb2.UpdateUserRepositoryRequest(user_id=1),
                metadata=[(INTER_LAYER_AUTH_HEADER, WRONG)],
            )
        assert exc.value.code() == grpc.StatusCode.UNAUTHENTICATED
        repo.update.assert_not_called()

    def test_health_check_also_requires_credential(self, repo_server):
        channel, _ = repo_server
        stub = repository_service_pb2_grpc.RepositoryServiceStub(channel)
        with pytest.raises(grpc.RpcError) as exc:
            stub.HealthCheck(common_pb2.Empty())
        assert exc.value.code() == grpc.StatusCode.UNAUTHENTICATED

    def test_delete_with_correct_credential_via_client_interceptor(self, repo_server):
        channel, repo = repo_server
        stub = repository_service_pb2_grpc.RepositoryServiceStub(authenticated_channel(channel, SECRET))
        resp = stub.DeleteUser(repository_service_pb2.DeleteUserRepositoryRequest(user_id=1))
        assert resp.success is True
        repo.delete.assert_called_once_with(1)


class TestServeRefusesWithoutSecret:
    @pytest.mark.parametrize('module_path', [
        'app.grpc_protos.servers.repository_service_server',
        'app.grpc_protos.servers.user_service_server',
    ])
    def test_serve_refuses_to_start(self, module_path, monkeypatch):
        import importlib
        module = importlib.import_module(module_path)
        monkeypatch.delenv('GRPC_SHARED_SECRET', raising=False)
        with patch('app.create_app') as create_app, patch('grpc.server') as grpc_server:
            with pytest.raises(InterLayerSecretError):
                module.serve(port=0)
            create_app.assert_not_called()
            grpc_server.assert_not_called()


class TestClientsRequireSecret:
    def test_grpc_communication_refuses_without_secret(self, monkeypatch):
        from app.communication.impl.grpc_impl import (
            GRPCRepositoryCommunicationImpl,
            GRPCServiceCommunicationImpl,
        )
        from app.communication.interfaces import DeploymentMode
        monkeypatch.delenv('GRPC_SHARED_SECRET', raising=False)
        with pytest.raises(InterLayerSecretError):
            GRPCServiceCommunicationImpl(['service:50051'], DeploymentMode.LAYERED)
        with pytest.raises(InterLayerSecretError):
            GRPCRepositoryCommunicationImpl(['repository:50052'], DeploymentMode.LAYERED)

    def test_user_service_server_rejects_unauthenticated(self, monkeypatch):
        server = grpc.server(
            futures.ThreadPoolExecutor(max_workers=2),
            interceptors=[InterLayerAuthServerInterceptor(SECRET)],
        )
        user_service_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(_FakeApp()), server)
        port = server.add_insecure_port('127.0.0.1:0')
        server.start()
        try:
            channel = grpc.insecure_channel(f'127.0.0.1:{port}')
            stub = user_service_pb2_grpc.UserServiceStub(channel)
            with pytest.raises(grpc.RpcError) as exc:
                stub.HealthCheck(common_pb2.Empty())
            assert exc.value.code() == grpc.StatusCode.UNAUTHENTICATED
            ok = user_service_pb2_grpc.UserServiceStub(authenticated_channel(channel, SECRET))
            assert ok.HealthCheck(common_pb2.Empty()).status == 'healthy'
        finally:
            server.stop(0)
