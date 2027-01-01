# Changelog

## [1.3.35](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.34...v1.3.35) (2027-01-01)


### Bug Fixes

* **deps:** update dependency celery-redbeat to v2.5.1 ([#401](https://github.com/jrjohn/arcana-cloud-python/issues/401)) ([10a54eb](https://github.com/jrjohn/arcana-cloud-python/commit/10a54eb52a8a67e4c6c19174e66b3429a32653d7))

## [1.3.34](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.33...v1.3.34) (2026-12-31)


### Bug Fixes

* **deps:** update dependency celery-redbeat to v2.5.0 ([#400](https://github.com/jrjohn/arcana-cloud-python/issues/400)) ([8c2fc6c](https://github.com/jrjohn/arcana-cloud-python/commit/8c2fc6c2a06c1ece99f78a37a37f16b212701302))
* make the README quick start work on Linux ([#398](https://github.com/jrjohn/arcana-cloud-python/issues/398)) ([2957ad6](https://github.com/jrjohn/arcana-cloud-python/commit/2957ad6bca83e0aba788c6bb2b4e8822947b8713))

## [1.3.33](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.32...v1.3.33) (2026-12-30)


### Bug Fixes

* **ci:** the smoke test no longer misses text that is there ([#394](https://github.com/jrjohn/arcana-cloud-python/issues/394)) ([581f94b](https://github.com/jrjohn/arcana-cloud-python/commit/581f94b11dc90bdfa072e4848ca808e27c4bebb3))
* **deps:** update dependency anyio to v4.17.0 ([#397](https://github.com/jrjohn/arcana-cloud-python/issues/397)) ([5ae3ecc](https://github.com/jrjohn/arcana-cloud-python/commit/5ae3ecc0fb0870f2ddb4f2e006c3dfd8026e4509))
* **deps:** update dependency flask-cors to v6.1.0 ([#396](https://github.com/jrjohn/arcana-cloud-python/issues/396)) ([10d7be2](https://github.com/jrjohn/arcana-cloud-python/commit/10d7be249e6b8e6c3e773b9cd97318a691298d42))

## [1.3.32](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.31...v1.3.32) (2026-12-29)


### Bug Fixes

* **deps:** update dependency coverage to v7.18.1 ([#388](https://github.com/jrjohn/arcana-cloud-python/issues/388)) ([2ab06a4](https://github.com/jrjohn/arcana-cloud-python/commit/2ab06a444d90fb7069531b86284a187b0b6440f0))
* **deps:** update dependency jrjohn/arcana-arch-qube to v0.8.1 ([#389](https://github.com/jrjohn/arcana-cloud-python/issues/389)) ([f64f42d](https://github.com/jrjohn/arcana-cloud-python/commit/f64f42d37f18537a5235124494804e6542657709))
* **deps:** update dependency jrjohn/arcana-arch-qube to v0.8.3 ([#390](https://github.com/jrjohn/arcana-cloud-python/issues/390)) ([0bb6d95](https://github.com/jrjohn/arcana-cloud-python/commit/0bb6d9579f325d0404a4c0b7f6fe4db728537b1f))
* **deps:** update dependency jrjohn/arcana-arch-qube to v0.8.4 ([#393](https://github.com/jrjohn/arcana-cloud-python/issues/393)) ([098276d](https://github.com/jrjohn/arcana-cloud-python/commit/098276d761151f9d1b03ee73209e88e2614c2486))
* leave CORS to the application and stop allowing credentials at the proxies ([#384](https://github.com/jrjohn/arcana-cloud-python/issues/384)) ([1c8d5f8](https://github.com/jrjohn/arcana-cloud-python/commit/1c8d5f8e16bdb09094fc1c9bbbf5cbaab54782b0))
* the rate limit counters are kept in Redis, as configured ([6cd27c0](https://github.com/jrjohn/arcana-cloud-python/commit/6cd27c0a67b241ac323a65fbd1de9d218e4791ab))

## [1.3.31](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.30...v1.3.31) (2026-12-26)


### Bug Fixes

* **deps:** update dependency python-dotenv to v1.2.5 ([#382](https://github.com/jrjohn/arcana-cloud-python/issues/382)) ([42f2a0f](https://github.com/jrjohn/arcana-cloud-python/commit/42f2a0fae76851546429cf511db08148c110e193))

## [1.3.30](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.29...v1.3.30) (2026-12-25)


### Bug Fixes

* **deps:** update dependency pyyaml to v6.0.5 ([#381](https://github.com/jrjohn/arcana-cloud-python/issues/381)) ([3c2724f](https://github.com/jrjohn/arcana-cloud-python/commit/3c2724fa68b8d511a2fc207b88515280a0aa139c))
* **security:** require signing secrets at start-up ([#379](https://github.com/jrjohn/arcana-cloud-python/issues/379)) ([9b57c32](https://github.com/jrjohn/arcana-cloud-python/commit/9b57c32382615091e0f4d0e27171202fcceb3ac7))

## [1.3.29](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.28...v1.3.29) (2026-12-22)


### Documentation

* **readme:** sync gRPC version badge with requirements.txt (1.86.0 -&gt; 1.86.1) ([#376](https://github.com/jrjohn/arcana-cloud-python/issues/376)) ([cc03366](https://github.com/jrjohn/arcana-cloud-python/commit/cc03366c578f82d802498e199bab162b874027de))
* **readme:** sync version badges with config [skip ci] ([cc03366](https://github.com/jrjohn/arcana-cloud-python/commit/cc03366c578f82d802498e199bab162b874027de))

## [1.3.28](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.27...v1.3.28) (2026-12-22)


### Bug Fixes

* **deps:** update dependency authlib to v1.10.0 ([#374](https://github.com/jrjohn/arcana-cloud-python/issues/374)) ([86b8195](https://github.com/jrjohn/arcana-cloud-python/commit/86b81958535cdafe9f7b1224dd04dde576f52ee2))
* **deps:** update dependency jrjohn/arcana-arch-qube to v0.7.7 ([#373](https://github.com/jrjohn/arcana-cloud-python/issues/373)) ([c36b0ca](https://github.com/jrjohn/arcana-cloud-python/commit/c36b0ca2bccc6a3216286a09f9793eab719a64f6))

## [1.3.27](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.26...v1.3.27) (2026-12-21)


### Bug Fixes

* **deps:** update dependency jrjohn/arcana-arch-qube to v0.7.6 ([#371](https://github.com/jrjohn/arcana-cloud-python/issues/371)) ([e4a6a17](https://github.com/jrjohn/arcana-cloud-python/commit/e4a6a17910595ea4c2d2e3ea9b21addc97591f80))

## [1.3.26](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.25...v1.3.26) (2026-12-18)


### Bug Fixes

* **deps:** update dependency ruff to v0.17.8 ([#366](https://github.com/jrjohn/arcana-cloud-python/issues/366)) ([69ee860](https://github.com/jrjohn/arcana-cloud-python/commit/69ee8604c0e004d6e2ab5ad108f649de6f05eb0b))

## [1.3.25](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.24...v1.3.25) (2026-12-17)


### Bug Fixes

* **deps:** update dependency faker to v40.83.0 ([#367](https://github.com/jrjohn/arcana-cloud-python/issues/367)) ([d6eabee](https://github.com/jrjohn/arcana-cloud-python/commit/d6eabee07538ddc97d00ba9c7347aab7431b44e9))

## [1.3.24](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.23...v1.3.24) (2026-12-17)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.12 ([#363](https://github.com/jrjohn/arcana-cloud-python/issues/363)) ([810a5cf](https://github.com/jrjohn/arcana-cloud-python/commit/810a5cfe7e22b1d301aacfbb887aa5a45b2203e3))
* **deps:** update dependency mypy to v2.5.0 ([#364](https://github.com/jrjohn/arcana-cloud-python/issues/364)) ([b3b7510](https://github.com/jrjohn/arcana-cloud-python/commit/b3b7510d718d3bd55e12bf940143747174ede3c5))

## [1.3.23](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.22...v1.3.23) (2026-12-15)


### Bug Fixes

* **deps:** update dependency tqdm to v4.70.2 ([#361](https://github.com/jrjohn/arcana-cloud-python/issues/361)) ([0c31cfc](https://github.com/jrjohn/arcana-cloud-python/commit/0c31cfceabb1634fe74037fae4e0490bec645f73))

## [1.3.22](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.21...v1.3.22) (2026-12-15)


### Bug Fixes

* **deps:** update dependency jrjohn/arcana-arch-qube to v0.7.3 ([#358](https://github.com/jrjohn/arcana-cloud-python/issues/358)) ([388350d](https://github.com/jrjohn/arcana-cloud-python/commit/388350d1c6d8f8231c783c27be8b27c60cd9d8f7))
* **deps:** update dependency redis to v8.2.1 ([#359](https://github.com/jrjohn/arcana-cloud-python/issues/359)) ([0f5c91e](https://github.com/jrjohn/arcana-cloud-python/commit/0f5c91e71a2804464e0fa121d1a74005daac7a4c))

## [1.3.21](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.20...v1.3.21) (2026-12-15)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.86.1 ([#355](https://github.com/jrjohn/arcana-cloud-python/issues/355)) ([1e57b6d](https://github.com/jrjohn/arcana-cloud-python/commit/1e57b6df9c16ff5a684196c4a02b5fb2933ef298))

## [1.3.20](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.19...v1.3.20) (2026-12-15)


### Bug Fixes

* **deps:** update dependency grpcio to v1.86.1 ([#354](https://github.com/jrjohn/arcana-cloud-python/issues/354)) ([28ca853](https://github.com/jrjohn/arcana-cloud-python/commit/28ca8534f3425c79ed4de4a3f88882f901b4d5af))

## [1.3.19](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.18...v1.3.19) (2026-12-12)


### Bug Fixes

* **deps:** update dependency pytest-xdist to v3.9.0 ([#352](https://github.com/jrjohn/arcana-cloud-python/issues/352)) ([e1c3315](https://github.com/jrjohn/arcana-cloud-python/commit/e1c331536548f4dc98fb37da685fee715081b8f4))

## [1.3.18](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.17...v1.3.18) (2026-12-11)


### Bug Fixes

* **deps:** update dependency idna to v3.22 ([#350](https://github.com/jrjohn/arcana-cloud-python/issues/350)) ([bb5cebf](https://github.com/jrjohn/arcana-cloud-python/commit/bb5cebfac63d6fa0b9c8fefe1cd9dd91bdc623c8))
* **deps:** update dependency ruff to v0.17.7 ([#349](https://github.com/jrjohn/arcana-cloud-python/issues/349)) ([292b407](https://github.com/jrjohn/arcana-cloud-python/commit/292b407978d529ea581ff678ded7772b38ff706b))

## [1.3.17](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.16...v1.3.17) (2026-12-10)


### Bug Fixes

* **deps:** update dependency jrjohn/arcana-arch-qube to v0.7.2 ([#341](https://github.com/jrjohn/arcana-cloud-python/issues/341)) ([3f0d3f0](https://github.com/jrjohn/arcana-cloud-python/commit/3f0d3f05b261ea3bb9d6004ae369a73fcc88564b))

## [1.3.16](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.15...v1.3.16) (2026-12-10)


### Bug Fixes

* **security:** 加強內部端點存取控制 ([#344](https://github.com/jrjohn/arcana-cloud-python/issues/344)) ([bff91aa](https://github.com/jrjohn/arcana-cloud-python/commit/bff91aaf158a3bfb9331df35b97aff96f5384fdf))
* **security:** 強化層間 gRPC 存取控制 ([#345](https://github.com/jrjohn/arcana-cloud-python/issues/345)) ([578b791](https://github.com/jrjohn/arcana-cloud-python/commit/578b79190ef1ca79da9e072c5a817d3efc4619bc))


### Documentation

* **readme:** README 只寫做到的事 + readme-claims 對照檔 ([#342](https://github.com/jrjohn/arcana-cloud-python/issues/342)) ([7526991](https://github.com/jrjohn/arcana-cloud-python/commit/752699169162f9d9d0b6b71bc287605c0c090371))
* **readme:** README 只寫做到的事,加 readme-claims 對照檔 ([7526991](https://github.com/jrjohn/arcana-cloud-python/commit/752699169162f9d9d0b6b71bc287605c0c090371))

## [1.3.15](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.14...v1.3.15) (2026-12-09)


### Bug Fixes

* **deps:** update python docker tag to v3.15.3 ([#338](https://github.com/jrjohn/arcana-cloud-python/issues/338)) ([6fb129b](https://github.com/jrjohn/arcana-cloud-python/commit/6fb129bd450e0ff213bafcae1165a4e4a650f889))

## [1.3.14](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.13...v1.3.14) (2026-12-07)


### Bug Fixes

* **security:** 移除無認證的 /api/public/users API ([#333](https://github.com/jrjohn/arcana-cloud-python/issues/333)) ([d5d2c75](https://github.com/jrjohn/arcana-cloud-python/commit/d5d2c7582c0f9accb5867e65f39e0823315d1f4f))

## [1.3.13](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.12...v1.3.13) (2026-12-06)


### Bug Fixes

* **deps:** update dependency black to v26.12.0 ([#330](https://github.com/jrjohn/arcana-cloud-python/issues/330)) ([a3ee947](https://github.com/jrjohn/arcana-cloud-python/commit/a3ee947e017da6076142fcb4e4a56531d628c47f))
* **image:** python 51 → 0 high ([#329](https://github.com/jrjohn/arcana-cloud-python/issues/329)) ([02cb589](https://github.com/jrjohn/arcana-cloud-python/commit/02cb5895d124c7519e4c326888b335ddcde704f1))
* **image:** 出貨映像改 python:3.15-alpine,高風險弱點 51 → 0 ([02cb589](https://github.com/jrjohn/arcana-cloud-python/commit/02cb5895d124c7519e4c326888b335ddcde704f1))

## [1.3.12](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.11...v1.3.12) (2026-12-06)


### Bug Fixes

* **image:** 3/230 → 0/51 critical/high ([#327](https://github.com/jrjohn/arcana-cloud-python/issues/327)) ([6e3b2b3](https://github.com/jrjohn/arcana-cloud-python/commit/6e3b2b37a0fdbf0d7f347cac9cd56a79082422df))
* **image:** 執行映像移除 -dev 套件與 pip,critical 3→0、high 230→51 ([6e3b2b3](https://github.com/jrjohn/arcana-cloud-python/commit/6e3b2b37a0fdbf0d7f347cac9cd56a79082422df))

## [1.3.11](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.10...v1.3.11) (2026-12-04)


### Bug Fixes

* **deps:** update dependency sqlalchemy to v2.1.10 ([#325](https://github.com/jrjohn/arcana-cloud-python/issues/325)) ([efca997](https://github.com/jrjohn/arcana-cloud-python/commit/efca997b7c96f457581edb16bdb924c47de08a37))

## [1.3.10](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.9...v1.3.10) (2026-12-04)


### Bug Fixes

* **deps:** update dependency cryptography to v51.0.1 ([#322](https://github.com/jrjohn/arcana-cloud-python/issues/322)) ([1d6428e](https://github.com/jrjohn/arcana-cloud-python/commit/1d6428ebc03f283af8bfdbd7b8aa90a6db6ec80f))
* **deps:** update dependency idna to v3.21 ([#323](https://github.com/jrjohn/arcana-cloud-python/issues/323)) ([833de9b](https://github.com/jrjohn/arcana-cloud-python/commit/833de9b8b49a8ee680d86ff9bd28b17c0ef16dca))

## [1.3.9](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.8...v1.3.9) (2026-12-03)


### Bug Fixes

* **deps:** update dependency idna to v3.20 ([#320](https://github.com/jrjohn/arcana-cloud-python/issues/320)) ([0bfba08](https://github.com/jrjohn/arcana-cloud-python/commit/0bfba080ef6eeeb258df5f8c7752be8ac1397962))

## [1.3.8](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.7...v1.3.8) (2026-12-03)


### Bug Fixes

* **security:** safe-qube 53.8 → 93.8 ([#318](https://github.com/jrjohn/arcana-cloud-python/issues/318)) ([2beb5e5](https://github.com/jrjohn/arcana-cloud-python/commit/2beb5e5ac1ace022448e53eff96c09d84713d5f0))

## [1.3.7](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.6...v1.3.7) (2026-12-02)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.11 ([#315](https://github.com/jrjohn/arcana-cloud-python/issues/315)) ([52b1fe0](https://github.com/jrjohn/arcana-cloud-python/commit/52b1fe05c5f0072f1fc28449b14036719284af0f))
* **deps:** update dependency faker to v40.69.0 ([#316](https://github.com/jrjohn/arcana-cloud-python/issues/316)) ([b8fe57f](https://github.com/jrjohn/arcana-cloud-python/commit/b8fe57f7dd51ab239f659e8ec35f9bb957252b8f))

## [1.3.6](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.5...v1.3.6) (2026-12-02)


### Bug Fixes

* **deps:** update dependency cryptography to v51 ([#313](https://github.com/jrjohn/arcana-cloud-python/issues/313)) ([dd39974](https://github.com/jrjohn/arcana-cloud-python/commit/dd399746591772c1442927cd9a2e206b3530cd42))

## [1.3.5](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.4...v1.3.5) (2026-12-01)


### Bug Fixes

* **deps:** update dependency anyio to v4.16.0 ([#307](https://github.com/jrjohn/arcana-cloud-python/issues/307)) ([aefa79e](https://github.com/jrjohn/arcana-cloud-python/commit/aefa79efc3bc74a7d025f88f8801e3f4c35802f7))
* **deps:** update dependency httpx to v0.29.0 ([#310](https://github.com/jrjohn/arcana-cloud-python/issues/310)) ([f99c379](https://github.com/jrjohn/arcana-cloud-python/commit/f99c379bf6bff67cdfec276f400feccb0c8d0c99))

## [1.3.4](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.3...v1.3.4) (2026-12-01)


### Bug Fixes

* **deps:** update dependency certifi to v2026.11.20 ([#308](https://github.com/jrjohn/arcana-cloud-python/issues/308)) ([ac8a0a0](https://github.com/jrjohn/arcana-cloud-python/commit/ac8a0a0fa767c39f0f77a1af22d531a8932fb13e))

## [1.3.3](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.2...v1.3.3) (2026-12-01)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.86.0 ([#303](https://github.com/jrjohn/arcana-cloud-python/issues/303)) ([5bbe295](https://github.com/jrjohn/arcana-cloud-python/commit/5bbe295b5bc4886e249cb509dfdf3281262da92f))
* **readme:** point gRPC badge at the committed 1.86.0 svg [skip ci] ([baa53a2](https://github.com/jrjohn/arcana-cloud-python/commit/baa53a22adf1f9725adae9a2bb8c08b745c6ecbe))


### Documentation

* **readme:** sync version badges with config [skip ci] ([510e46e](https://github.com/jrjohn/arcana-cloud-python/commit/510e46ea046b7e3ab6803712f447b20c18a32b01))

## [1.3.2](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.1...v1.3.2) (2026-11-30)


### Bug Fixes

* **deps:** update dependency grpcio to v1.86.0 ([#302](https://github.com/jrjohn/arcana-cloud-python/issues/302)) ([70b1178](https://github.com/jrjohn/arcana-cloud-python/commit/70b117859ec10a33d854c63f45c6144d6b0e2472))

## [1.3.1](https://github.com/jrjohn/arcana-cloud-python/compare/v1.3.0...v1.3.1) (2026-11-29)


### Bug Fixes

* **deps:** update dependency coverage to v7.18.0 ([#298](https://github.com/jrjohn/arcana-cloud-python/issues/298)) ([ac16664](https://github.com/jrjohn/arcana-cloud-python/commit/ac166648e7897abf411bf075e6e00a9881e83dcc))
* **deps:** update dependency flask-marshmallow to v1.6.0 ([#299](https://github.com/jrjohn/arcana-cloud-python/issues/299)) ([06056fc](https://github.com/jrjohn/arcana-cloud-python/commit/06056fced122692c39090b5fc7783c6f853a086f))

## [1.3.0](https://github.com/jrjohn/arcana-cloud-python/compare/v1.2.2...v1.3.0) (2026-11-25)


### Features

* enforce arch-check locally (Claude Code Stop hook + pre-push) ([#292](https://github.com/jrjohn/arcana-cloud-python/issues/292)) ([a64979a](https://github.com/jrjohn/arcana-cloud-python/commit/a64979acc5669dcf644269ea22e37f34cbe2b9c3))


### Documentation

* README start-here (AGENTS.md, new-app, hooks, arch-check) ([#291](https://github.com/jrjohn/arcana-cloud-python/issues/291)) ([014ef7c](https://github.com/jrjohn/arcana-cloud-python/commit/014ef7cab5b8e668fb4a08e7151ab48a3d514f6f))

## [1.2.2](https://github.com/jrjohn/arcana-cloud-python/compare/v1.2.1...v1.2.2) (2026-11-24)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.85.4 ([#286](https://github.com/jrjohn/arcana-cloud-python/issues/286)) ([ae3cc73](https://github.com/jrjohn/arcana-cloud-python/commit/ae3cc73cd4cee967e5522d3441888eb9cdb51a60))

## [1.2.1](https://github.com/jrjohn/arcana-cloud-python/compare/v1.2.0...v1.2.1) (2026-11-24)


### Bug Fixes

* **deps:** update dependency grpcio to v1.85.4 ([#285](https://github.com/jrjohn/arcana-cloud-python/issues/285)) ([ca7953b](https://github.com/jrjohn/arcana-cloud-python/commit/ca7953b269ae6db4e109db34895cb379e3a297f4))

## [1.2.0](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.83...v1.2.0) (2026-11-24)


### Features

* AGENTS.md + scaffolding + arch-check so AI agents follow the layered architecture ([#283](https://github.com/jrjohn/arcana-cloud-python/issues/283)) ([a075011](https://github.com/jrjohn/arcana-cloud-python/commit/a075011302915f4842a1afd6adcc2e094d55f5f3))
* make the template self-explaining to AI agents (AGENTS.md, scaffolding, hook, arch-check) ([a075011](https://github.com/jrjohn/arcana-cloud-python/commit/a075011302915f4842a1afd6adcc2e094d55f5f3))

## [1.1.83](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.82...v1.1.83) (2026-11-23)


### Bug Fixes

* **deps:** update dependency coverage to v7.17.5 ([#280](https://github.com/jrjohn/arcana-cloud-python/issues/280)) ([d991501](https://github.com/jrjohn/arcana-cloud-python/commit/d991501d180731bf1fa7c8c939828766dde0e219))
* **deps:** update redis docker tag to v8.12 ([#281](https://github.com/jrjohn/arcana-cloud-python/issues/281)) ([e3972d3](https://github.com/jrjohn/arcana-cloud-python/commit/e3972d39adc531a07fc9a532c9ef0bffe6ad2cb9))

## [1.1.82](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.81...v1.1.82) (2026-11-23)


### Bug Fixes

* **deps:** update dependency redis to v8.2.0 ([#278](https://github.com/jrjohn/arcana-cloud-python/issues/278)) ([61709c6](https://github.com/jrjohn/arcana-cloud-python/commit/61709c621d1217173884682a74c21f0f50bf4ea0))

## [1.1.81](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.80...v1.1.81) (2026-11-20)


### Bug Fixes

* **deps:** update dependency coverage to v7.17.4 ([#275](https://github.com/jrjohn/arcana-cloud-python/issues/275)) ([70b4349](https://github.com/jrjohn/arcana-cloud-python/commit/70b4349aefa37ae87c33f65b7ec9393a75418a86))
* **deps:** update dependency faker to v40.63.0 ([#276](https://github.com/jrjohn/arcana-cloud-python/issues/276)) ([801891e](https://github.com/jrjohn/arcana-cloud-python/commit/801891e5fed880640cc64423f32b0e38551f8954))

## [1.1.80](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.79...v1.1.80) (2026-11-20)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.10 ([#273](https://github.com/jrjohn/arcana-cloud-python/issues/273)) ([34ab8cf](https://github.com/jrjohn/arcana-cloud-python/commit/34ab8cf539058fc9b9a783f4fffe0c3b1e10fac9))

## [1.1.79](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.78...v1.1.79) (2026-11-20)


### Bug Fixes

* **deps:** update dependency ruff to v0.17.6 ([#271](https://github.com/jrjohn/arcana-cloud-python/issues/271)) ([f679a54](https://github.com/jrjohn/arcana-cloud-python/commit/f679a54317f9ed623a2655659e5d92966d6be128))

## [1.1.78](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.77...v1.1.78) (2026-11-18)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.85.3 ([#268](https://github.com/jrjohn/arcana-cloud-python/issues/268)) ([d9c8162](https://github.com/jrjohn/arcana-cloud-python/commit/d9c816262030b6417d738fd7dd28fb6a320543b1))

## [1.1.77](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.76...v1.1.77) (2026-11-18)


### Bug Fixes

* **deps:** update dependency grpcio to v1.85.3 ([#267](https://github.com/jrjohn/arcana-cloud-python/issues/267)) ([720e235](https://github.com/jrjohn/arcana-cloud-python/commit/720e235ebe084d034d3df1d00270fae4c890eb5c))

## [1.1.76](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.75...v1.1.76) (2026-11-17)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.9 ([#264](https://github.com/jrjohn/arcana-cloud-python/issues/264)) ([3775892](https://github.com/jrjohn/arcana-cloud-python/commit/3775892d5b27cf7a00760309f4912ba06db75022))

## [1.1.75](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.74...v1.1.75) (2026-11-16)


### Bug Fixes

* **deps:** update dependency sqlalchemy to v2.1.9 ([#262](https://github.com/jrjohn/arcana-cloud-python/issues/262)) ([66e53d9](https://github.com/jrjohn/arcana-cloud-python/commit/66e53d9a38fd4617167c50b68498ddb49bc0f843))

## [1.1.74](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.73...v1.1.74) (2026-11-16)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.8 ([#260](https://github.com/jrjohn/arcana-cloud-python/issues/260)) ([328bcc6](https://github.com/jrjohn/arcana-cloud-python/commit/328bcc6fb3f810f6ef71a99529287451ed827e58))

## [1.1.73](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.72...v1.1.73) (2026-11-14)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.6 ([#258](https://github.com/jrjohn/arcana-cloud-python/issues/258)) ([cf5674e](https://github.com/jrjohn/arcana-cloud-python/commit/cf5674e59e9db0b979b63f05247f9d60c743687e))

## [1.1.72](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.71...v1.1.72) (2026-11-13)


### Bug Fixes

* **deps:** update dependency pytest-asyncio to v1.5.0 ([#256](https://github.com/jrjohn/arcana-cloud-python/issues/256)) ([0aebb73](https://github.com/jrjohn/arcana-cloud-python/commit/0aebb73ed466deff12c56e5f6e4f451b6950a941))
* **deps:** update dependency ruff to v0.17.5 ([#255](https://github.com/jrjohn/arcana-cloud-python/issues/255)) ([6473d88](https://github.com/jrjohn/arcana-cloud-python/commit/6473d8867505df3b7773d7bb115f6c7258d9a256))

## [1.1.71](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.70...v1.1.71) (2026-11-13)


### Bug Fixes

* **deps:** update dependency coverage to v7.17.3 ([#252](https://github.com/jrjohn/arcana-cloud-python/issues/252)) ([ca10837](https://github.com/jrjohn/arcana-cloud-python/commit/ca10837c7a1a4005b78ddf35eaafb316b8cf9c41))
* **deps:** update dependency gunicorn to v27.0.1 ([#253](https://github.com/jrjohn/arcana-cloud-python/issues/253)) ([311cf6e](https://github.com/jrjohn/arcana-cloud-python/commit/311cf6e6e7d1caf1fc1b659389ccbe86ec317f40))

## [1.1.70](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.69...v1.1.70) (2026-11-11)


### Bug Fixes

* **deps:** update dependency faker to v40.54.0 ([#250](https://github.com/jrjohn/arcana-cloud-python/issues/250)) ([2bab797](https://github.com/jrjohn/arcana-cloud-python/commit/2bab797316de12c091923bf65b3e8a1d1d26e099))
* **deps:** update dependency gunicorn to v27 ([#249](https://github.com/jrjohn/arcana-cloud-python/issues/249)) ([4f9341b](https://github.com/jrjohn/arcana-cloud-python/commit/4f9341b22548cc2a75ee7e8cb0b9cabc93e34ed8))

## [1.1.69](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.68...v1.1.69) (2026-11-09)


### Bug Fixes

* **deps:** update dependency faker to v40.52.0 ([#247](https://github.com/jrjohn/arcana-cloud-python/issues/247)) ([3fbdbdf](https://github.com/jrjohn/arcana-cloud-python/commit/3fbdbdf81ec2b3331f033cca1bd18e9515cae774))

## [1.1.68](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.67...v1.1.68) (2026-11-09)


### Bug Fixes

* **deps:** update dependency pymysql to v1.2.4 ([#245](https://github.com/jrjohn/arcana-cloud-python/issues/245)) ([e9e7a92](https://github.com/jrjohn/arcana-cloud-python/commit/e9e7a9215ec15d9c5b73abc204ff7b9fce131a8f))

## [1.1.67](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.66...v1.1.67) (2026-11-06)


### Bug Fixes

* **deps:** update dependency celery to v5.7.0 ([#243](https://github.com/jrjohn/arcana-cloud-python/issues/243)) ([95d6f9d](https://github.com/jrjohn/arcana-cloud-python/commit/95d6f9dad3c7c385875493c855ec6ba5f220043d))

## [1.1.66](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.65...v1.1.66) (2026-11-05)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.5 ([#240](https://github.com/jrjohn/arcana-cloud-python/issues/240)) ([cc510aa](https://github.com/jrjohn/arcana-cloud-python/commit/cc510aa9dee3e8c7be4205ff5b32df3c9c7a2d48))
* **deps:** update dependency ruff to v0.17.4 ([#241](https://github.com/jrjohn/arcana-cloud-python/issues/241)) ([a85ed9d](https://github.com/jrjohn/arcana-cloud-python/commit/a85ed9d5498024972d16fb9596835a8ff4839a88))

## [1.1.65](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.64...v1.1.65) (2026-11-04)


### Bug Fixes

* **deps:** update dependency coverage to v7.17.2 ([#237](https://github.com/jrjohn/arcana-cloud-python/issues/237)) ([d761f4c](https://github.com/jrjohn/arcana-cloud-python/commit/d761f4ccfce43594898eee4635c8e9929b062e31))
* **deps:** update dependency marshmallow to v4.4.0 ([#238](https://github.com/jrjohn/arcana-cloud-python/issues/238)) ([d5d893e](https://github.com/jrjohn/arcana-cloud-python/commit/d5d893e76ac3528e64284a765039e2ccad1c3e5c))

## [1.1.64](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.63...v1.1.64) (2026-11-04)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.4 ([#234](https://github.com/jrjohn/arcana-cloud-python/issues/234)) ([e75a48c](https://github.com/jrjohn/arcana-cloud-python/commit/e75a48cdc5c9314ccd44f2405b39cd5bccf28190))
* **deps:** update dependency sqlalchemy to v2.1.8 ([#235](https://github.com/jrjohn/arcana-cloud-python/issues/235)) ([7e5ad0c](https://github.com/jrjohn/arcana-cloud-python/commit/7e5ad0cc06a23911a520bff0dd933ab9cba561ad))

## [1.1.63](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.62...v1.1.63) (2026-11-03)


### Bug Fixes

* **deps:** update dependency coverage to v7.17.1 ([#231](https://github.com/jrjohn/arcana-cloud-python/issues/231)) ([21e560a](https://github.com/jrjohn/arcana-cloud-python/commit/21e560a4b8ada4da52fb2480d23a8530b3a23784))
* **deps:** update dependency sqlalchemy to v2.1.7 ([#232](https://github.com/jrjohn/arcana-cloud-python/issues/232)) ([273fbaf](https://github.com/jrjohn/arcana-cloud-python/commit/273fbafeb470ef79ab4f17c9aeeb013a6beb490d))

## [1.1.62](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.61...v1.1.62) (2026-11-03)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.3 ([#229](https://github.com/jrjohn/arcana-cloud-python/issues/229)) ([1a03d96](https://github.com/jrjohn/arcana-cloud-python/commit/1a03d9650c1f46a4bba8c37c853d547207c7382e))

## [1.1.61](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.60...v1.1.61) (2026-11-01)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.2 ([#226](https://github.com/jrjohn/arcana-cloud-python/issues/226)) ([358028e](https://github.com/jrjohn/arcana-cloud-python/commit/358028e1e00a13d821021652f5765084f566275c))
* **deps:** update dependency pytest-asyncio to v1.4.1.post1 ([#227](https://github.com/jrjohn/arcana-cloud-python/issues/227)) ([dca704e](https://github.com/jrjohn/arcana-cloud-python/commit/dca704e1d5d4f1581395105634d00b1caa2a7867))

## [1.1.60](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.59...v1.1.60) (2026-10-31)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.85.1 ([#223](https://github.com/jrjohn/arcana-cloud-python/issues/223)) ([feb1601](https://github.com/jrjohn/arcana-cloud-python/commit/feb160123d493bb7ad60e6374b0ad53631f27ec1))

## [1.1.59](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.58...v1.1.59) (2026-10-31)


### Bug Fixes

* **deps:** update dependency grpcio to v1.85.1 ([#222](https://github.com/jrjohn/arcana-cloud-python/issues/222)) ([8f74b66](https://github.com/jrjohn/arcana-cloud-python/commit/8f74b6611cd07f07c9fd2851958d7681ab4a073d))

## [1.1.58](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.57...v1.1.58) (2026-10-29)


### Bug Fixes

* **deps:** update dependency flake8 to v7.5.0 ([#220](https://github.com/jrjohn/arcana-cloud-python/issues/220)) ([871dd7e](https://github.com/jrjohn/arcana-cloud-python/commit/871dd7e50bff33ab58e70e9461f5106857df60be))

## [1.1.57](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.56...v1.1.57) (2026-10-28)


### Bug Fixes

* **deps:** update dependency faker to v40.44.0 ([#218](https://github.com/jrjohn/arcana-cloud-python/issues/218)) ([8842aa4](https://github.com/jrjohn/arcana-cloud-python/commit/8842aa478fd09b2ae40c46d2ce099018d03010d7))
* **deps:** update dependency mypy to v2.4.1 ([#217](https://github.com/jrjohn/arcana-cloud-python/issues/217)) ([a62b4e8](https://github.com/jrjohn/arcana-cloud-python/commit/a62b4e8d9ca3fd9019c3fb244a9d7934d894a240))

## [1.1.56](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.55...v1.1.56) (2026-10-28)


### Bug Fixes

* **deps:** update dependency pytest to v9.2.0 ([#215](https://github.com/jrjohn/arcana-cloud-python/issues/215)) ([91867c9](https://github.com/jrjohn/arcana-cloud-python/commit/91867c919c8cf58aa5f67f9da781765f6b878b1a))

## [1.1.55](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.54...v1.1.55) (2026-10-27)


### Bug Fixes

* **deps:** update dependency ruff to v0.17.3 ([#213](https://github.com/jrjohn/arcana-cloud-python/issues/213)) ([ac4bead](https://github.com/jrjohn/arcana-cloud-python/commit/ac4bead3c663521255acddc18e6e40b88ed085f6))

## [1.1.54](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.53...v1.1.54) (2026-10-26)


### Bug Fixes

* **deps:** update python docker tag to v3.15.2 ([#211](https://github.com/jrjohn/arcana-cloud-python/issues/211)) ([acd1b46](https://github.com/jrjohn/arcana-cloud-python/commit/acd1b4693afdd6e2c7a7f0dcaae4f0f2ff3618d9))

## [1.1.53](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.52...v1.1.53) (2026-10-26)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.85.0 ([#208](https://github.com/jrjohn/arcana-cloud-python/issues/208)) ([19cb18c](https://github.com/jrjohn/arcana-cloud-python/commit/19cb18cabb6cb5116324b1bb81367262a5c9435b))

## [1.1.52](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.51...v1.1.52) (2026-10-26)


### Bug Fixes

* **deps:** update dependency grpcio to v1.85.0 ([#207](https://github.com/jrjohn/arcana-cloud-python/issues/207)) ([cd65803](https://github.com/jrjohn/arcana-cloud-python/commit/cd658039f2e43b775fe25ae5c80924bc00f7d596))

## [1.1.51](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.50...v1.1.51) (2026-10-25)


### Bug Fixes

* **deps:** update dependency pytest-asyncio to v1.4.1 ([#205](https://github.com/jrjohn/arcana-cloud-python/issues/205)) ([03a0dca](https://github.com/jrjohn/arcana-cloud-python/commit/03a0dca431d725c6d2c0e36e1bce4c7c7a880ac4))

## [1.1.50](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.49...v1.1.50) (2026-10-23)


### Bug Fixes

* **deps:** update dependency ruff to v0.17.2 ([#201](https://github.com/jrjohn/arcana-cloud-python/issues/201)) ([f16ef84](https://github.com/jrjohn/arcana-cloud-python/commit/f16ef8433fdf3d0b06a8e2ddc0f253b8872f1cfd))

## [1.1.49](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.48...v1.1.49) (2026-10-23)


### Bug Fixes

* **deps:** update dependency coverage to v7.17.0 ([#202](https://github.com/jrjohn/arcana-cloud-python/issues/202)) ([8105e72](https://github.com/jrjohn/arcana-cloud-python/commit/8105e72dedca300e70ed3516c4ceec2d5b298db5))

## [1.1.48](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.47...v1.1.48) (2026-10-23)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.84.1 ([#198](https://github.com/jrjohn/arcana-cloud-python/issues/198)) ([90675d9](https://github.com/jrjohn/arcana-cloud-python/commit/90675d90f0d6e0cc3421f0b6090fb27bb7def331))

## [1.1.47](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.46...v1.1.47) (2026-10-22)


### Bug Fixes

* **deps:** update dependency grpcio to v1.84.1 ([#197](https://github.com/jrjohn/arcana-cloud-python/issues/197)) ([b7b63ac](https://github.com/jrjohn/arcana-cloud-python/commit/b7b63ac64cca7a1c174d901788feaf69630b676b))

## [1.1.46](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.45...v1.1.46) (2026-10-22)


### Bug Fixes

* **deps:** update dependency alembic to v1.20.1 ([#194](https://github.com/jrjohn/arcana-cloud-python/issues/194)) ([bf0e8ee](https://github.com/jrjohn/arcana-cloud-python/commit/bf0e8ee53412da2c64ca8365f858dc8d5ecfa578))
* **deps:** update python docker tag to v3.15.1 ([#195](https://github.com/jrjohn/arcana-cloud-python/issues/195)) ([9f30cbf](https://github.com/jrjohn/arcana-cloud-python/commit/9f30cbfe5c87be3f9cbec2d1ee1c166745c8c05a))

## [1.1.45](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.44...v1.1.45) (2026-10-21)


### Bug Fixes

* **deps:** update dependency sqlalchemy to v2.1.6 ([#191](https://github.com/jrjohn/arcana-cloud-python/issues/191)) ([d44584a](https://github.com/jrjohn/arcana-cloud-python/commit/d44584a0f84c8952e502f472259090d03459455d))
* **deps:** update mysql docker tag to v26.10 ([#192](https://github.com/jrjohn/arcana-cloud-python/issues/192)) ([47ff96e](https://github.com/jrjohn/arcana-cloud-python/commit/47ff96ec908993d2e8f25bd77d2b1cacff8205da))

## [1.1.44](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.43...v1.1.44) (2026-10-17)


### Bug Fixes

* **deps:** update dependency pytest-mock to v3.17.0 ([#189](https://github.com/jrjohn/arcana-cloud-python/issues/189)) ([3e8bfe9](https://github.com/jrjohn/arcana-cloud-python/commit/3e8bfe98be42f7f7cca57ff944ae05694cc21bc4))

## [1.1.43](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.42...v1.1.43) (2026-10-16)


### Bug Fixes

* **deps:** update dependency ruff to v0.17.1 ([#186](https://github.com/jrjohn/arcana-cloud-python/issues/186)) ([f9e7d32](https://github.com/jrjohn/arcana-cloud-python/commit/f9e7d32e17de47ce2b5fca7bc8e7f12040b1f090))
* **deps:** update dependency sqlalchemy to v2.1.5 ([#187](https://github.com/jrjohn/arcana-cloud-python/issues/187)) ([9843a05](https://github.com/jrjohn/arcana-cloud-python/commit/9843a05d9c28533d8eda084e93bc51e3656a9986))

## [1.1.42](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.41...v1.1.42) (2026-10-14)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.1 ([#184](https://github.com/jrjohn/arcana-cloud-python/issues/184)) ([dc2c69b](https://github.com/jrjohn/arcana-cloud-python/commit/dc2c69b363a6e30ed4fed10b7a28098f2a386fdb))

## [1.1.41](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.40...v1.1.41) (2026-10-14)


### Bug Fixes

* **deps:** update dependency authlib to v1.9.0 ([#182](https://github.com/jrjohn/arcana-cloud-python/issues/182)) ([90e2384](https://github.com/jrjohn/arcana-cloud-python/commit/90e2384fcfb98da2f56aaeb60c27399b8559a24f))

## [1.1.40](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.39...v1.1.40) (2026-10-12)


### Bug Fixes

* **deps:** update python docker tag ([#180](https://github.com/jrjohn/arcana-cloud-python/issues/180)) ([2adfd9f](https://github.com/jrjohn/arcana-cloud-python/commit/2adfd9fe1ecb02068ab9b101922405a48510c8ad))

## [1.1.39](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.38...v1.1.39) (2026-10-10)


### Bug Fixes

* **deps:** update dependency black to v26.10.1 ([#178](https://github.com/jrjohn/arcana-cloud-python/issues/178)) ([2334860](https://github.com/jrjohn/arcana-cloud-python/commit/2334860aadcf3468484f1f070ce312ef2d7d33ce))

## [1.1.38](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.37...v1.1.38) (2026-10-10)


### Bug Fixes

* **deps:** update dependency faker to v40.43.0 ([#174](https://github.com/jrjohn/arcana-cloud-python/issues/174)) ([9bd64ca](https://github.com/jrjohn/arcana-cloud-python/commit/9bd64ca58660301b3242d1eb745683058a87d79d))

## [1.1.37](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.36...v1.1.37) (2026-10-10)


### Bug Fixes

* **deps:** update dependency ruff to v0.17.0 ([#175](https://github.com/jrjohn/arcana-cloud-python/issues/175)) ([3271cea](https://github.com/jrjohn/arcana-cloud-python/commit/3271cea133b4e7a171b3ddede188bffcf9ab2c1a))

## [1.1.36](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.35...v1.1.36) (2026-10-07)


### Bug Fixes

* **deps:** update dependency sqlalchemy to v2.1.4 ([#172](https://github.com/jrjohn/arcana-cloud-python/issues/172)) ([d48bf91](https://github.com/jrjohn/arcana-cloud-python/commit/d48bf91737bd169760845dbb8c25830393f67a4d))

## [1.1.35](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.34...v1.1.35) (2026-10-05)


### Bug Fixes

* **deps:** update dependency faker to v40.41.0 ([#170](https://github.com/jrjohn/arcana-cloud-python/issues/170)) ([ed33e93](https://github.com/jrjohn/arcana-cloud-python/commit/ed33e936ebfc708747657865e9f34c84826a095f))

## [1.1.34](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.33...v1.1.34) (2026-10-04)


### Bug Fixes

* **deps:** update dependency black to v26.10.0 ([#168](https://github.com/jrjohn/arcana-cloud-python/issues/168)) ([591d0bb](https://github.com/jrjohn/arcana-cloud-python/commit/591d0bbb9d24ec3bee927d99d409379bf4718f7f))

## [1.1.33](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.32...v1.1.33) (2026-10-02)


### Bug Fixes

* **deps:** update dependency sqlalchemy to v2.1.3 ([#166](https://github.com/jrjohn/arcana-cloud-python/issues/166)) ([7736d0c](https://github.com/jrjohn/arcana-cloud-python/commit/7736d0c521dd0695559daea88399fadce22e8ba6))

## [1.1.32](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.31...v1.1.32) (2026-10-02)


### Bug Fixes

* **deps:** update dependency sqlalchemy to v2.1.2 ([#163](https://github.com/jrjohn/arcana-cloud-python/issues/163)) ([2219860](https://github.com/jrjohn/arcana-cloud-python/commit/221986009eb622afea475d67c7ac69ea3f90856f))
* **deps:** update python docker tag to v3.14.8 ([#164](https://github.com/jrjohn/arcana-cloud-python/issues/164)) ([6e68231](https://github.com/jrjohn/arcana-cloud-python/commit/6e68231c3ac3a4b1298bca30b50c0f346c4effab))

## [1.1.31](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.30...v1.1.31) (2026-10-02)


### Bug Fixes

* **deps:** update dependency mypy to v2.4.0 ([#161](https://github.com/jrjohn/arcana-cloud-python/issues/161)) ([c5b3c17](https://github.com/jrjohn/arcana-cloud-python/commit/c5b3c171fb6fcfafa2a27163f61977fcc627ebf8))
* **deps:** update dependency ruff to v0.16.10 ([#160](https://github.com/jrjohn/arcana-cloud-python/issues/160)) ([1b35083](https://github.com/jrjohn/arcana-cloud-python/commit/1b35083f0fe1d2dc4864d77d9d62d2d7a6f6a5be))

## [1.1.30](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.29...v1.1.30) (2026-10-01)


### Bug Fixes

* **deps:** update dependency python-dotenv to v1.2.4 ([#158](https://github.com/jrjohn/arcana-cloud-python/issues/158)) ([805c558](https://github.com/jrjohn/arcana-cloud-python/commit/805c55875afaba8da83f5fd88b361404b65e7ecd))

## [1.1.29](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.28...v1.1.29) (2026-09-30)


### Bug Fixes

* **deps:** update dependency cryptography to v50.0.2 ([#156](https://github.com/jrjohn/arcana-cloud-python/issues/156)) ([ba71845](https://github.com/jrjohn/arcana-cloud-python/commit/ba718452fa2fd0a4e816849edee0d84a21418a1c))

## [1.1.28](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.27...v1.1.28) (2026-09-29)


### Bug Fixes

* **deps:** update dependency faker to v40.40.0 ([#153](https://github.com/jrjohn/arcana-cloud-python/issues/153)) ([b345bf4](https://github.com/jrjohn/arcana-cloud-python/commit/b345bf46ad1e78e3f07948f0e308153f504ce76f))

## [1.1.27](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.26...v1.1.27) (2026-09-28)


### Bug Fixes

* **deps:** update dependency pyjwt to v2.15.1 ([#151](https://github.com/jrjohn/arcana-cloud-python/issues/151)) ([24c83f9](https://github.com/jrjohn/arcana-cloud-python/commit/24c83f9fa0021826bd80291a618bf037c8c36a2b))

## [1.1.26](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.25...v1.1.26) (2026-09-27)


### Bug Fixes

* **deps:** update dependency coverage to v7.16.2 ([#148](https://github.com/jrjohn/arcana-cloud-python/issues/148)) ([478ec6f](https://github.com/jrjohn/arcana-cloud-python/commit/478ec6f05bf9b30cf8fe31c36619c984c112d7a3))
* **deps:** update dependency pytest-mock to v3.16.0 ([#149](https://github.com/jrjohn/arcana-cloud-python/issues/149)) ([b513647](https://github.com/jrjohn/arcana-cloud-python/commit/b513647bf83545b6d5467a6f84e73be48991832e))

## [1.1.25](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.24...v1.1.25) (2026-09-26)


### Bug Fixes

* **deps:** update dependency sqlalchemy to v2.1.1 ([#146](https://github.com/jrjohn/arcana-cloud-python/issues/146)) ([56c1996](https://github.com/jrjohn/arcana-cloud-python/commit/56c19967375166f21f320105b8d4739dd822d5ac))

## [1.1.24](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.23...v1.1.24) (2026-09-25)


### Bug Fixes

* **deps:** update dependency ruff to v0.16.9 ([#143](https://github.com/jrjohn/arcana-cloud-python/issues/143)) ([d2e18f1](https://github.com/jrjohn/arcana-cloud-python/commit/d2e18f15e8a88e2f673a26260b0609cae8aaf571))
* **deps:** update dependency sqlalchemy to v2.1.0 ([#144](https://github.com/jrjohn/arcana-cloud-python/issues/144)) ([f84a687](https://github.com/jrjohn/arcana-cloud-python/commit/f84a6873f338c0b3182526449594f9bd9f598002))

## [1.1.23](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.22...v1.1.23) (2026-09-24)


### Bug Fixes

* **deps:** update dependency pyjwt to v2.15.0 ([#141](https://github.com/jrjohn/arcana-cloud-python/issues/141)) ([75ae345](https://github.com/jrjohn/arcana-cloud-python/commit/75ae3458b501bbd07bd9013f92091df4e86dabc7))

## [1.1.22](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.21...v1.1.22) (2026-09-23)


### Bug Fixes

* **deps:** update dependency flake8 to v7.4.1 ([#139](https://github.com/jrjohn/arcana-cloud-python/issues/139)) ([fe604c3](https://github.com/jrjohn/arcana-cloud-python/commit/fe604c3be606719419329ac29d1ffbc0cdf1f896))

## [1.1.21](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.20...v1.1.21) (2026-09-22)


### Bug Fixes

* **deps:** update dependency flake8 to v7.4.0 ([#133](https://github.com/jrjohn/arcana-cloud-python/issues/133)) ([a6eb102](https://github.com/jrjohn/arcana-cloud-python/commit/a6eb102d38c11a6ec2f5af429bb70d710efd5d1b))
* **deps:** update dependency flower to v2.2.0 ([#134](https://github.com/jrjohn/arcana-cloud-python/issues/134)) ([cfea912](https://github.com/jrjohn/arcana-cloud-python/commit/cfea912e641de9f5096dcfde2b758aae9097d91b))

## [1.1.20](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.19...v1.1.20) (2026-09-21)


### Bug Fixes

* **deps:** update dependency python-json-logger to v4.2.0 ([#131](https://github.com/jrjohn/arcana-cloud-python/issues/131)) ([3f2ffd4](https://github.com/jrjohn/arcana-cloud-python/commit/3f2ffd46937be52d040cf21ee636721c3a1bb5f4))

## [1.1.19](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.18...v1.1.19) (2026-09-21)


### Bug Fixes

* **deps:** update dependency gunicorn to v26.2.0 ([#128](https://github.com/jrjohn/arcana-cloud-python/issues/128)) ([147a31b](https://github.com/jrjohn/arcana-cloud-python/commit/147a31bbc2ce9d3b029bfb806181383680e8402f))
* **deps:** update dependency pyjwt to v2.14.0 ([#129](https://github.com/jrjohn/arcana-cloud-python/issues/129)) ([bbffe66](https://github.com/jrjohn/arcana-cloud-python/commit/bbffe6607a9584f172d9fca0db5c729ea446c3c7))

## [1.1.18](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.17...v1.1.18) (2026-09-19)


### Bug Fixes

* **deps:** update dependency grpcio-tools to v1.84.0 ([#126](https://github.com/jrjohn/arcana-cloud-python/issues/126)) ([c981912](https://github.com/jrjohn/arcana-cloud-python/commit/c98191288b2f70e10c970cbcf2d6e493c24e1384))
* **deps:** update dependency pymysql to v1.2.3 ([#125](https://github.com/jrjohn/arcana-cloud-python/issues/125)) ([6029c54](https://github.com/jrjohn/arcana-cloud-python/commit/6029c54c74c97e44a1d192effbbac71b39972ac6))

## [1.1.17](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.16...v1.1.17) (2026-09-16)


### Bug Fixes

* **deps:** update dependency grpcio to v1.84.0 ([#123](https://github.com/jrjohn/arcana-cloud-python/issues/123)) ([c97c6e8](https://github.com/jrjohn/arcana-cloud-python/commit/c97c6e8d352d49e1465d8ff9139db9257fc49635))
* **deps:** update dependency ruff to v0.16.8 ([#122](https://github.com/jrjohn/arcana-cloud-python/issues/122)) ([a8d614c](https://github.com/jrjohn/arcana-cloud-python/commit/a8d614c56075d2ef4b190030be57ebc27a11cbe7))

## [1.1.16](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.15...v1.1.16) (2026-09-15)


### Bug Fixes

* **deps:** update dependency faker to v40.39.0 ([#120](https://github.com/jrjohn/arcana-cloud-python/issues/120)) ([d8068fc](https://github.com/jrjohn/arcana-cloud-python/commit/d8068fcfa36df44314f8f200e23cd2f0719d7ab3))
* **deps:** update dependency sqlalchemy to v2.0.54 ([#119](https://github.com/jrjohn/arcana-cloud-python/issues/119)) ([34e61e9](https://github.com/jrjohn/arcana-cloud-python/commit/34e61e95b7b5e8cf7f87c3da238a4357e0c85044))

## [1.1.15](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.14...v1.1.15) (2026-09-15)


### Bug Fixes

* **deps:** update dependency authlib to v1.8.0 ([#116](https://github.com/jrjohn/arcana-cloud-python/issues/116)) ([700bca3](https://github.com/jrjohn/arcana-cloud-python/commit/700bca3f76cc86cc6096bbf2a2a8fee93dcf0399))
* **deps:** update dependency coverage to v7.16.1 ([#117](https://github.com/jrjohn/arcana-cloud-python/issues/117)) ([40bbe0d](https://github.com/jrjohn/arcana-cloud-python/commit/40bbe0d12c9ba420814e56e24661c31292d50ba5))

## [1.1.14](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.13...v1.1.14) (2026-09-15)


### Bug Fixes

* **deps:** update dependency ruff to v0.16.7 ([#113](https://github.com/jrjohn/arcana-cloud-python/issues/113)) ([09aa1eb](https://github.com/jrjohn/arcana-cloud-python/commit/09aa1eb8ed4e4f5c48f1c6158f48ea54699e73cf))
* **deps:** update dependency sqlalchemy to v2.0.53 ([#114](https://github.com/jrjohn/arcana-cloud-python/issues/114)) ([2d0769c](https://github.com/jrjohn/arcana-cloud-python/commit/2d0769cd623f257adc0017fc30432f08bdb92937))

## [1.1.13](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.12...v1.1.13) (2026-09-14)


### Documentation

* sync README versions + CI badges ([a126c50](https://github.com/jrjohn/arcana-cloud-python/commit/a126c502d49ba4eff2de87b29b42c66a1b613c4f))

## [1.1.12](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.11...v1.1.12) (2026-09-14)


### Bug Fixes

* **deps:** update dependency cryptography to v50.0.1 ([#110](https://github.com/jrjohn/arcana-cloud-python/issues/110)) ([6a12d9d](https://github.com/jrjohn/arcana-cloud-python/commit/6a12d9dcb96feea1ff0a2e5699b211ea4b25f8f0))


### Documentation

* sync README versions + CI badges ([b0cb6a8](https://github.com/jrjohn/arcana-cloud-python/commit/b0cb6a8ed73554491d8b3a4d633c29884dd454f5))

## [1.1.11](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.10...v1.1.11) (2026-08-13)


### Documentation

* **readme:** fix drifted gRPC badge 1.82→1.83.0 (match grpcio) ([#99](https://github.com/jrjohn/arcana-cloud-python/issues/99)) ([47e2c28](https://github.com/jrjohn/arcana-cloud-python/commit/47e2c286ea9e791c8ba8fdfe59225244d8fd7c7c))

## [1.1.10](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.9...v1.1.10) (2026-07-12)


### Documentation

* sync README versions + CI badges ([42e0720](https://github.com/jrjohn/arcana-cloud-python/commit/42e07208ba10d7d69b61f3b6cd28e21fe6eed0eb))

## [1.1.9](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.8...v1.1.9) (2026-07-10)


### Bug Fixes

* **deps:** bump grpcio to 1.82.1 to unblock grpcio-tools 1.82.1 ([935a191](https://github.com/jrjohn/arcana-cloud-python/commit/935a19123aa89cf49e6ee1555593e50c0e8720fe))

## [1.1.8](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.7...v1.1.8) (2026-07-09)


### Documentation

* sync README versions + CI badges ([7c29c09](https://github.com/jrjohn/arcana-cloud-python/commit/7c29c09e648e593c2cc96404a9effb8ff4d0509f))

## [1.1.7](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.6...v1.1.7) (2026-07-08)


### Documentation

* sync README versions + CI badges ([3fb3500](https://github.com/jrjohn/arcana-cloud-python/commit/3fb3500d8ebb1848646a69b84187652d64519bae))

## [1.1.6](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.5...v1.1.6) (2026-06-19)


### Documentation

* sync README versions + CI badges ([45d480f](https://github.com/jrjohn/arcana-cloud-python/commit/45d480f5dd0a81816b029e4aa93053f6481c7d35))

## [1.1.5](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.4...v1.1.5) (2026-06-15)


### Documentation

* sync README versions + CI badges ([337c9d8](https://github.com/jrjohn/arcana-cloud-python/commit/337c9d8b43f6cbf33a7cf3d2bc3ebaa9b5f00056))

## [1.1.4](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.3...v1.1.4) (2026-06-14)


### Documentation

* sync README versions + CI badges ([ec5e158](https://github.com/jrjohn/arcana-cloud-python/commit/ec5e158f354961cea2a7a2a697ffc497369c8a46))

## [1.1.3](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.2...v1.1.3) (2026-06-14)


### Documentation

* sync README versions + CI badges ([dc34c19](https://github.com/jrjohn/arcana-cloud-python/commit/dc34c19f5d309656464851baa0ec1dafab6b0f4c))

## [1.1.2](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.1...v1.1.2) (2026-06-14)


### Documentation

* sync README versions with manifests ([3e13ca5](https://github.com/jrjohn/arcana-cloud-python/commit/3e13ca5c852f650fa18f3d5bd1ac6f68f5d45ce4))

## [1.1.1](https://github.com/jrjohn/arcana-cloud-python/compare/v1.1.0...v1.1.1) (2026-06-12)


### Documentation

* sync README versions with manifests ([111aec1](https://github.com/jrjohn/arcana-cloud-python/commit/111aec108c06801c2264415628547d8dceef5f7f))

## [1.1.0](https://github.com/jrjohn/arcana-cloud-python/compare/v1.0.0...v1.1.0) (2026-06-11)


### Features

* add comprehensive unit tests for repository, di_container, communication, schemas, tasks, decorators layers ([cc39f97](https://github.com/jrjohn/arcana-cloud-python/commit/cc39f97d604d574b173798aa8acaaf7677e973f0))
* add DAO layer following arcana-cloud-springboot pattern ([7112eea](https://github.com/jrjohn/arcana-cloud-python/commit/7112eead978fddfefe3d7111c9a3ba57fc208986))
* add layered gRPC CI + K8s gRPC CI integration tests ([ce16f64](https://github.com/jrjohn/arcana-cloud-python/commit/ce16f64f3fdec68441c1c60bec187b2bd1014020))


### Bug Fixes

* add --cov-config=.coveragerc to pytest addopts ([5602e0a](https://github.com/jrjohn/arcana-cloud-python/commit/5602e0a6f154d1af9f8f139feee15df35b006c28))
* add case-sensitivity file rename to Dockerfile.ci (mirrors Dockerfile.test) ([01e155a](https://github.com/jrjohn/arcana-cloud-python/commit/01e155a6c91679f36067a9002ef105594b7e702c))
* add netcat+curl to Dockerfile.ci, fix kubectl apply in kind-smoke-test ([b6471e4](https://github.com/jrjohn/arcana-cloud-python/commit/b6471e4ba282b5e0340716659701b6cced5e8169))
* **arch-qube:** add DAO layer (controller-service-repo-dao rule) ([2ea8938](https://github.com/jrjohn/arcana-cloud-python/commit/2ea893818a20904e97d87f4308b8a6af78c84b99))
* **arch-qube:** merge impl-naming fix with remote file renames ([6c7148c](https://github.com/jrjohn/arcana-cloud-python/commit/6c7148c127d2744da24ddda7cb571ea9f39ef726))
* **arch-qube:** rename communication impl classes to follow impl-naming convention ([963f40a](https://github.com/jrjohn/arcana-cloud-python/commit/963f40a7d87618080608685c4e565910a25fc361))
* **arch-qube:** rename direct.py→direct_impl.py, http_rest.py→http_rest_impl.py (impl-naming rule) ([8525603](https://github.com/jrjohn/arcana-cloud-python/commit/8525603829001963d223cd82c589bc701b6d0647))
* **ci:** extract pytest coverage via docker cp so SonarQube gate passes ([83e9473](https://github.com/jrjohn/arcana-cloud-python/commit/83e9473161b587577588948ffdde6c2398ceab46))
* **ci:** harden python gates + fix Layered-gRPC missing-env-file bug ([32dc03c](https://github.com/jrjohn/arcana-cloud-python/commit/32dc03c10354b1511c12c0c33f9801ffbeb040d5))
* **ci:** make OAuth token expiry tz-safe in layered mode + align decorator tests ([6b61025](https://github.com/jrjohn/arcana-cloud-python/commit/6b61025781d0e354c85cf5bbcd5d072a21ba3f8a))
* **ci:** wire auth decorators through DI so token validation works in layered gRPC ([a9014d7](https://github.com/jrjohn/arcana-cloud-python/commit/a9014d73c13a316b23a055581319cfa2e5d50872))
* connect Jenkins to Docker network + delete stale kind cluster ([0630086](https://github.com/jrjohn/arcana-cloud-python/commit/0630086fc50c50321d8c13fffecc7a24dd463e3f))
* correct auth URL to /api/v1/auth and use MagicMock for User in tests ([04ab835](https://github.com/jrjohn/arcana-cloud-python/commit/04ab8358159fa1f6659b108718f38377597b56dd))
* correct test failures from build [#51](https://github.com/jrjohn/arcana-cloud-python/issues/51) ([1132c8d](https://github.com/jrjohn/arcana-cloud-python/commit/1132c8d9bacc18abe2245dbc9a3bfba4ad116096))
* **coverage:** exclude wsgi.py and Config.py from coverage (entry-point/config code) ([0d6e51a](https://github.com/jrjohn/arcana-cloud-python/commit/0d6e51a21cc6e85cc0fa056c81dabbb6372b075b))
* exclude grpc_protos from coverage + sonar analysis ([4ed1d96](https://github.com/jrjohn/arcana-cloud-python/commit/4ed1d9644a11f2009efc3fc3f292331f08f35e3d))
* improve path resolution in fix_coverage.py ([bbd7a11](https://github.com/jrjohn/arcana-cloud-python/commit/bbd7a115efa3106a23282ee84eefce70c79a394b))
* K8s S6865/S6873/S6892/S6864/S6897 + S6697 DATABASE_URL to Secret; compose S6697 to env_file ([645d839](https://github.com/jrjohn/arcana-cloud-python/commit/645d839c9eaf2794d7bebf6993072d8cfe043d1d))
* multiple test assertion and mock corrections ([8f4bc95](https://github.com/jrjohn/arcana-cloud-python/commit/8f4bc959a760307333d79eb7a1b8e1e6e121c4af))
* patch the source modules instead: ([52d14b6](https://github.com/jrjohn/arcana-cloud-python/commit/52d14b668b4f44276e0450e29f3c414dcf1658e5))
* patch urllib3 Retry.method_whitelist → allowed_methods in controller test conftest ([d77b7ed](https://github.com/jrjohn/arcana-cloud-python/commit/d77b7ed9790ea807f7e02333b34939d22b95bda1))
* remaining 16 test failures - mock methods, timezone, response format ([b1bff60](https://github.com/jrjohn/arcana-cloud-python/commit/b1bff60dd9bc653cb88ad9fbe533a84b2bbf8be3))
* remove line number=0 entries from coverage.xml before SonarQube import ([01abd78](https://github.com/jrjohn/arcana-cloud-python/commit/01abd78efdb069d5434bc0493312d65d89898ce2))
* resolve residual issues - S6796 NOSONAR on TypeVar function sigs, k8s redis-dev S6865/S6870, S6697 WONTFIX ([493b3d3](https://github.com/jrjohn/arcana-cloud-python/commit/493b3d3c7cab642356c3b829a56b658fc79dd12e))
* resolve SonarQube issues - S1481, S1172, S5886, S2737, S6353, S6476, S3516, S3776 ([250db7c](https://github.com/jrjohn/arcana-cloud-python/commit/250db7c2917632f2ad8abda2ad94e23744de7ef2))
* resolve SonarQube issues - S6903 datetime.utcnow, S6596/S7020 docker/k8s, S6865/S6870/S6897 k8s, S6792/S6796/S5890/S7519/S3457 python, S6697 secrets NOSONAR ([834a1ac](https://github.com/jrjohn/arcana-cloud-python/commit/834a1aca8db13f978d388759e767361a51544804))
* resolve SonarQube S5754/S1192/S3776 critical issues ([12ecfd8](https://github.com/jrjohn/arcana-cloud-python/commit/12ecfd88ecefdbe338ac27c3cf97bd682f9da052))
* restore test constants broken by S1192 fix ([ea5262b](https://github.com/jrjohn/arcana-cloud-python/commit/ea5262bf66da2b841ab866d31a2739f2a8ac926f))
* S6697 residual - K8s DATABASE_URL to base64/data; rm .env.ci; nginx NOSONAR ([23886fc](https://github.com/jrjohn/arcana-cloud-python/commit/23886fc80fa7cef454e683530f62fd38db594ac7))
* **sonar:** comprehensive coverage exclusions for infra/routing code ([3ecef62](https://github.com/jrjohn/arcana-cloud-python/commit/3ecef629923c3673b278ebdc88e086072533465c))
* **sonar:** resolve all SonarQube violations across the codebase ([adb8112](https://github.com/jrjohn/arcana-cloud-python/commit/adb811215678ca8d86763b33e91838a54600206d))
* test patch target (direct→direct_impl) + coverage config ([813c9a4](https://github.com/jrjohn/arcana-cloud-python/commit/813c9a4ad70446262c1582e9c7044dd48b8b37a8))
* update broken test imports after direct.py→direct_impl.py rename + add sonar coverage config ([3a152a4](https://github.com/jrjohn/arcana-cloud-python/commit/3a152a4a09a6fb10023bdedc8b7ed6a229689b85))
* update communication factory test for monolithic mode ([36d44e1](https://github.com/jrjohn/arcana-cloud-python/commit/36d44e101c1ca937299433299df8030a95972559))
* use correct patch targets for lazy-imported auth dependencies ([52d14b6](https://github.com/jrjohn/arcana-cloud-python/commit/52d14b668b4f44276e0450e29f3c414dcf1658e5))
* use FLASK_ENV=development so DATABASE_URL is read correctly ([1810fb5](https://github.com/jrjohn/arcana-cloud-python/commit/1810fb5bea7643f81f3be2d75305d4e9ed8d2f0d))
* validate and strip out-of-range line numbers from coverage.xml ([8b5a9f5](https://github.com/jrjohn/arcana-cloud-python/commit/8b5a9f5ee508150625a9f67182af6394f057b83f))


### Documentation

* **readme:** fix Build badge -&gt; static shields.io [skip ci] ([6e71eeb](https://github.com/jrjohn/arcana-cloud-python/commit/6e71eeb42b4fecbec6c8c24c38f93dc47d717d1d))
* **readme:** fix Quality Gate badge -&gt; static shields.io [skip ci] ([c8fa179](https://github.com/jrjohn/arcana-cloud-python/commit/c8fa1799c807c6c542425f1bef1091df480097f3))
* **readme:** point Build badge at -mb job + live status [skip ci] ([2997b80](https://github.com/jrjohn/arcana-cloud-python/commit/2997b803fe7909b914bfe7cec9eabe4810a6fce3))
* **readme:** refresh agent-managed badges ([ddf89fe](https://github.com/jrjohn/arcana-cloud-python/commit/ddf89feb499a22c1a5c717bd27ea7fb451f9f3b3))
* **readme:** refresh agent-managed badges + sync gRPC version badge ([24ee305](https://github.com/jrjohn/arcana-cloud-python/commit/24ee305461e48f527f944b642d75b4cc8cfca695))
* **readme:** refresh agent-managed Build badge to passing [skip ci] ([6be9082](https://github.com/jrjohn/arcana-cloud-python/commit/6be9082eaca38f121a9cd4b6de47f8a35a77ee3b))
* **readme:** refresh Build badge to current status (building) [skip ci] ([739f6c4](https://github.com/jrjohn/arcana-cloud-python/commit/739f6c47bfee9858b130a1ea63b9e2e33b334d1d))
* **readme:** unify badges — center+segment Quality Gate block below architecture badges [skip ci] ([6754853](https://github.com/jrjohn/arcana-cloud-python/commit/6754853af4f24f416a5526140aec1f0eb3c7db83))
