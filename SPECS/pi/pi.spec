# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global pi_dir %{_libdir}/pi
%global workspaces telemetry schema tui codemode mcp ai agent coding-agent

Name:           pi
Version:        1.11.0
Release:        %autorelease
Summary:        Terminal coding agent with extensible tools and session management
License:        0BSD AND Apache-2.0 AND BSD-3-Clause AND BlueOak-1.0.0 AND ISC AND MIT AND Unlicense
URL:            https://pi.dev/
VCS:            git:https://github.com/earendil-works/pi.git
#!RemoteAsset:  sha256:07f66fd63c6beeb0a47fcec056b04a7bc925784fd7dbb1e816703f24795246fb
Source0:        https://github.com/earendil-works/pi/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# The typed catalog revision in nix/model-catalog.json is content-addressed.
#!RemoteAsset:  sha256:109c544c66d7ceeec93957d423b614d61b72d4973edd8f45ca67ebeb7c090fb3
Source1:        https://pi.dev/api/models/revisions/sha256-109c544c66d7ceeec93957d423b614d61b72d4973edd8f45ca67ebeb7c090fb3?types=chat,image,classifier#/pi-models.json
# Private dependencies of the coding-agent workspace, pinned by package-lock.json.
#!RemoteAsset:  sha256:dafba131471d2fe98faddbaed7fb8d590efa334dff881fdee6a0d8a6e1e2dfb2
Source2:        https://registry.npmjs.org/@anthropic-ai/sdk/-/sdk-0.129.0.tgz
#!RemoteAsset:  sha256:cb983616e2e7a81d0b9f454ca3bbc0892a58e3997e188a82f6c69d65191ab6ed
Source3:        https://registry.npmjs.org/@aws-sdk/client-bedrock-runtime/-/client-bedrock-runtime-3.1127.0.tgz
#!RemoteAsset:  sha256:553bcc5d5191b751bdf56f21a793f320fa9383c2e026b6dcc3988903e50eab8b
Source4:        https://registry.npmjs.org/@aws-sdk/core/-/core-3.977.9.tgz
#!RemoteAsset:  sha256:0a81fd770c8807da5854029f75712627f8ef9ab072789f10fe75bdc388affe35
Source5:        https://registry.npmjs.org/@aws-sdk/credential-provider-env/-/credential-provider-env-3.972.70.tgz
#!RemoteAsset:  sha256:2fdfd740abe32d1bf93fd12fe3bc7aecdf253b56ed00de36555178b6eb681a53
Source6:        https://registry.npmjs.org/@aws-sdk/credential-provider-http/-/credential-provider-http-3.972.72.tgz
#!RemoteAsset:  sha256:35541ba7111317142d225fd619bd51060c756dca7c369f40798ebf5066230dd6
Source7:        https://registry.npmjs.org/@aws-sdk/credential-provider-ini/-/credential-provider-ini-3.973.15.tgz
#!RemoteAsset:  sha256:c8f4051ea210213c7bf60fc0c4e757e295c5e33ea3addc1ef98b678690661234
Source8:        https://registry.npmjs.org/@aws-sdk/credential-provider-login/-/credential-provider-login-3.972.77.tgz
#!RemoteAsset:  sha256:2f8732219e361edc37fdb26fec538c8037d292daab9e6f30eb7166911a6b200c
Source9:        https://registry.npmjs.org/@aws-sdk/credential-provider-node/-/credential-provider-node-3.972.82.tgz
#!RemoteAsset:  sha256:09d70d8a8a3ce2191f4cdcac64b0f509d5a59e9953f915ea5d1736f4ebffda13
Source10:       https://registry.npmjs.org/@aws-sdk/credential-provider-process/-/credential-provider-process-3.972.70.tgz
#!RemoteAsset:  sha256:f6d80983c384e09007dcebc89e465941ffee15d6949ad52a782b6851369ec8de
Source11:       https://registry.npmjs.org/@aws-sdk/credential-provider-sso/-/credential-provider-sso-3.973.14.tgz
#!RemoteAsset:  sha256:a237c326d8b8abdc6e8ee7d8fe0b4a41843e65be6d5a791421d16cd26b1bf001
Source12:       https://registry.npmjs.org/@aws-sdk/token-providers/-/token-providers-3.1116.0.tgz
#!RemoteAsset:  sha256:633b4cf4eaf7dda2eaeadf67cad5e721982fe2103169911ba7dff18455269235
Source13:       https://registry.npmjs.org/@aws-sdk/credential-provider-web-identity/-/credential-provider-web-identity-3.972.76.tgz
#!RemoteAsset:  sha256:8c306adae5ad4a186353cd142cdcc67ebf4f13a2fb82efb275f7cceb52190042
Source14:       https://registry.npmjs.org/@aws-sdk/eventstream-handler-node/-/eventstream-handler-node-3.972.34.tgz
#!RemoteAsset:  sha256:9b44cb5e11aa78fbba889a005f7938440a0806872899da6d2e4b39232cbcf9ca
Source15:       https://registry.npmjs.org/@aws-sdk/middleware-eventstream/-/middleware-eventstream-3.972.29.tgz
#!RemoteAsset:  sha256:4cd547557c41c2de0b876067bf9ea8ff8fc807d3761ee2c56fa2461ab4237973
Source16:       https://registry.npmjs.org/@aws-sdk/middleware-websocket/-/middleware-websocket-3.972.52.tgz
#!RemoteAsset:  sha256:bfadc489d5343dc2908b9bb8c0a462d85fbca0ed6a41f7cf73b7c67ed5303951
Source17:       https://registry.npmjs.org/@aws-sdk/nested-clients/-/nested-clients-3.997.44.tgz
#!RemoteAsset:  sha256:1c42034f02a90a2cd974903106fd8c282c78e1974f1fe5a66f6cbd93c50083dc
Source18:       https://registry.npmjs.org/@aws-sdk/signature-v4-multi-region/-/signature-v4-multi-region-3.996.46.tgz
#!RemoteAsset:  sha256:d5d3a58a713bbedf87cbfb6a616a0057d1718fd46438bb1cd64b5517cf3c95c0
Source19:       https://registry.npmjs.org/@aws-sdk/token-providers/-/token-providers-3.1127.0.tgz
#!RemoteAsset:  sha256:a400c9da3fff45f069bf7771c5f911896e9bcc6f2c6912ed652c76e636f2f79a
Source20:       https://registry.npmjs.org/@aws-sdk/types/-/types-3.974.5.tgz
#!RemoteAsset:  sha256:2f632bbd74225007cee0ae683284269f643889da03dfbd0f179f6ad9bf45e71a
Source21:       https://registry.npmjs.org/@aws-sdk/xml-builder/-/xml-builder-3.972.40.tgz
#!RemoteAsset:  sha256:9ad184d7f16e463ca79668bdb5b16be0c421c1d1a289f6d6c5a26f39658cb667
Source22:       https://registry.npmjs.org/@aws/lambda-invoke-store/-/lambda-invoke-store-0.3.0.tgz
#!RemoteAsset:  sha256:178671999a0973c5165e5cec57f49ff4d9dd055523962763a771af6bc7e439b1
Source23:       https://registry.npmjs.org/@babel/runtime/-/runtime-7.29.10.tgz
#!RemoteAsset:  sha256:2361fece924ff86b49991de66bd8e8db0e3bbfcb8d9e1a4443bae89a23cba89f
Source24:       https://registry.npmjs.org/agent-base/-/agent-base-9.0.0.tgz
#!RemoteAsset:  sha256:f05f86b8d218916a4e8396ce375dcbd547e4ca5aec8fd9adeb2528b5dde940ed
Source25:       https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-9.1.0.tgz
#!RemoteAsset:  sha256:eb9ceeb55a32365b596e3c0aa6ed0c91704a107cd907ee499e35c48ec536e9b9
Source26:       https://registry.npmjs.org/@google/genai/-/genai-3.6.1.tgz
#!RemoteAsset:  sha256:d8eab172188bcaa83b950160fcd7c0b9dc68f44f7c470660e5d7f4c8a437d658
Source27:       https://registry.npmjs.org/@isaacs/nonrecursive-glob-match/-/nonrecursive-glob-match-1.1.0.tgz
#!RemoteAsset:  sha256:0041878b8209f2fa4bcc5e0666355ebc96ff97f360c3054ffe83dbb78ee1c119
Source28:       https://registry.npmjs.org/@protobufjs/aspromise/-/aspromise-1.1.2.tgz
#!RemoteAsset:  sha256:d67e6ee6e1445512478cdfc34c12144f579bdd9f06529eef3ef8d88f84031a6a
Source29:       https://registry.npmjs.org/@protobufjs/base64/-/base64-1.1.2.tgz
#!RemoteAsset:  sha256:20bafed1221bcba23a2450a841998edaef9a56bc2101d6e38c2117dd58a13a01
Source30:       https://registry.npmjs.org/@protobufjs/codegen/-/codegen-2.0.5.tgz
#!RemoteAsset:  sha256:5536b98cb7062e771c1dadd1828e352ebe40034f1480836f21c776ec372a797c
Source31:       https://registry.npmjs.org/@protobufjs/eventemitter/-/eventemitter-1.1.1.tgz
#!RemoteAsset:  sha256:54481d9c62debce1c38b0239f2358eeb3b73f7bb1ba3105bd6123fd81b8b7268
Source32:       https://registry.npmjs.org/@protobufjs/fetch/-/fetch-1.1.1.tgz
#!RemoteAsset:  sha256:20b3d612d53281b754602d52a8e6a6e09032169d5399e515f6f5e8b7d3de712d
Source33:       https://registry.npmjs.org/@protobufjs/float/-/float-1.0.2.tgz
#!RemoteAsset:  sha256:cc364ee910173c36d5734535a2bb53b8e7e86d2d219f27218158ab3f3dca328c
Source34:       https://registry.npmjs.org/@protobufjs/path/-/path-1.1.2.tgz
#!RemoteAsset:  sha256:f721dbd27282d2c7d1c2bf1ae9f7a03cc3ef9cf882fe469a32c14d1dae732703
Source35:       https://registry.npmjs.org/@protobufjs/pool/-/pool-1.1.0.tgz
#!RemoteAsset:  sha256:46ea4e6d025995a9e0a1ae98b4371e03179827d6dc09a7a0d4263a9b864673ef
Source36:       https://registry.npmjs.org/@protobufjs/utf8/-/utf8-1.1.1.tgz
#!RemoteAsset:  sha256:5a23015c1cd2c38e3c492dd96929985247b92f52d2ff0fb948d29edca52bc50a
Source37:       https://registry.npmjs.org/@silvia-odwyer/photon-node/-/photon-node-0.3.4.tgz
#!RemoteAsset:  sha256:3fdfde668cab2a1cc97e674dc9e93e6f9c49641690a83b6c4abffce0560c4a87
Source38:       https://registry.npmjs.org/@smithy/core/-/core-3.33.3.tgz
#!RemoteAsset:  sha256:01ce4798200c999ed16b932c90adfa63e83cd9b437bd8809c3ac68ced0310612
Source39:       https://registry.npmjs.org/@smithy/credential-provider-imds/-/credential-provider-imds-4.5.2.tgz
#!RemoteAsset:  sha256:e8d08130bff1b3aa99e738b9705fc9b5411dd6ce0f14371108a10ae968d79284
Source40:       https://registry.npmjs.org/@smithy/fetch-http-handler/-/fetch-http-handler-5.8.0.tgz
#!RemoteAsset:  sha256:e9d05919fbdee16d095febc4fb5a88da22a8e9e5bb7afc7fbd9d86e4fccf8eeb
Source41:       https://registry.npmjs.org/@smithy/node-http-handler/-/node-http-handler-4.12.1.tgz
#!RemoteAsset:  sha256:f07d2e1a06b1c2c181ae4bffefc3ed16c20938df87e3b3e08df03e1a3c533c95
Source42:       https://registry.npmjs.org/@smithy/signature-v4/-/signature-v4-5.7.3.tgz
#!RemoteAsset:  sha256:92b01fccd09d37575cd1f20caa879a986b07f53ad732a03163b98b602948e178
Source43:       https://registry.npmjs.org/@smithy/types/-/types-4.18.0.tgz
#!RemoteAsset:  sha256:0130711d2e0d3f87436c7825db1f35bd6134fba2eda64b0df43d781f9b6a596a
Source44:       https://registry.npmjs.org/@stablelib/base64/-/base64-1.0.1.tgz
#!RemoteAsset:  sha256:c32937b40ab720ef6242de0bf4c8b8e48f1e4a29fbb4cb9d9f596471ee58d5c4
Source45:       https://registry.npmjs.org/@types/node/-/node-22.19.19.tgz#/types-node-22.19.19.tgz
#!RemoteAsset:  sha256:7dd4a61668a9a4e8d4e903f1a254f94d53dafd3f316f2b9b597c5ad8c79cb57e
Source46:       https://registry.npmjs.org/agent-base/-/agent-base-7.1.4.tgz
#!RemoteAsset:  sha256:9025508d9125eee531bbc49ce3ae560183975ad595f058c378bd56af4152fb16
Source47:       https://registry.npmjs.org/balanced-match/-/balanced-match-4.0.4.tgz
#!RemoteAsset:  sha256:b1b7a945b52685269083425216d6597e33d97bf21699d656e92fdb3eb5210a85
Source48:       https://registry.npmjs.org/base64-js/-/base64-js-1.5.1.tgz
#!RemoteAsset:  sha256:f5a943ea290e66f64cb9adaaed2ff1b7c4ee02a4cca9d709d9c9c6c222512e82
Source49:       https://registry.npmjs.org/bignumber.js/-/bignumber.js-9.3.1.tgz
#!RemoteAsset:  sha256:9701a257a1e25b0caf9740a48979d4d955e61c0e4dfa7508d4a789eb4e41caa0
Source50:       https://registry.npmjs.org/bowser/-/bowser-2.14.1.tgz
#!RemoteAsset:  sha256:ef8448ec78f20b692f04fa6d01f39b5ab34c66404bea3429f5a39c6c9e0be8b4
Source51:       https://registry.npmjs.org/brace-expansion/-/brace-expansion-5.0.12.tgz
#!RemoteAsset:  sha256:8f455159e342103e7854ed6a4cc73edbab144d857917c88edefea862f09fe75a
Source52:       https://registry.npmjs.org/buffer-equal-constant-time/-/buffer-equal-constant-time-1.0.1.tgz
#!RemoteAsset:  sha256:85d0ce26b8a6098d3826d9ec17cf16c7a9326dfce3f2545ecc1133581c981399
Source53:       https://registry.npmjs.org/chalk/-/chalk-6.0.0.tgz
#!RemoteAsset:  sha256:0410553aef3843250cad63603c4d808217ac1ed9f16381879b8617696f64c101
Source54:       https://registry.npmjs.org/cross-spawn/-/cross-spawn-7.1.2.tgz
#!RemoteAsset:  sha256:a5742b1b775d0b29fb562ff7e12f7ca19874e1c47322087b47a79230791642a1
Source55:       https://registry.npmjs.org/data-uri-to-buffer/-/data-uri-to-buffer-4.0.1.tgz
#!RemoteAsset:  sha256:89c1ac9c946ee8905a875837114528e97eeae35e03be3190584b2216af43e4a7
Source56:       https://registry.npmjs.org/debug/-/debug-4.4.3.tgz
#!RemoteAsset:  sha256:ef51327ad58243cf533326219f5ebaa5029280bd0fafcc11f7c23156639593d6
Source57:       https://registry.npmjs.org/diff/-/diff-8.0.4.tgz
#!RemoteAsset:  sha256:487cb94dff2414772c3bb648a5e4e41c03cbbcc64263d08a56e36d735fc848fe
Source58:       https://registry.npmjs.org/ecdsa-sig-formatter/-/ecdsa-sig-formatter-1.0.11.tgz
#!RemoteAsset:  sha256:1d91d0b0faa50cba223fa937c7b5a4a662968b1d78b3e59dca5c917dd5cf72b2
Source59:       https://registry.npmjs.org/extend/-/extend-3.0.2.tgz
#!RemoteAsset:  sha256:4f897ea2594dc9cfb1250e7d4d0f65b4f105952a802fff2d06990bf1dc2c84f6
Source60:       https://registry.npmjs.org/fast-sha256/-/fast-sha256-1.3.0.tgz
#!RemoteAsset:  sha256:4abf0d58a4977fce2240e08c280a2bc59f5363e9553a4f236cea6d74cce40c52
Source61:       https://registry.npmjs.org/fetch-blob/-/fetch-blob-3.2.0.tgz
#!RemoteAsset:  sha256:1ff73b4138ea33f0fd0f41b67910409a2c8eb1b71a4cf1a4f8ab738a6e8487e9
Source62:       https://registry.npmjs.org/formdata-polyfill/-/formdata-polyfill-4.0.10.tgz
#!RemoteAsset:  sha256:231fb53f65108cb787acb02ae1a65e47ab9020d686575db5c07302867af17eb2
Source63:       https://registry.npmjs.org/gaxios/-/gaxios-7.1.4.tgz
#!RemoteAsset:  sha256:f9c3f2c868755c074152ecd291733c56c536678b0284c34c3613365bc730db94
Source64:       https://registry.npmjs.org/gcp-metadata/-/gcp-metadata-8.1.2.tgz
#!RemoteAsset:  sha256:4451f58e2f5a4ef27ae8b4ba25b64be97d3a8413dc8614a4321a10d418eee6d7
Source65:       https://registry.npmjs.org/get-east-asian-width/-/get-east-asian-width-1.6.0.tgz
#!RemoteAsset:  sha256:707a26e3dae617a5ae0a3758b8de8745ab942969f651643a76a84cbaf4ee1ba5
Source66:       https://registry.npmjs.org/google-auth-library/-/google-auth-library-10.6.2.tgz
#!RemoteAsset:  sha256:3a921c0d4e333f94be726fc2c0ce10025f8d87f8fae5affa01a52b2da7970bbd
Source67:       https://registry.npmjs.org/google-logging-utils/-/google-logging-utils-1.1.3.tgz
#!RemoteAsset:  sha256:3961374aa161e6fed80d6f4b6aaf2fb7eafd2c9e5be34e865b375f0114dd099c
Source68:       https://registry.npmjs.org/graceful-fs/-/graceful-fs-4.2.11.tgz
#!RemoteAsset:  sha256:292968c31d106f910fdd2e4d73a98d9bdf621e5f6e0244d9f3fbfc3572bea91e
Source69:       https://registry.npmjs.org/highlight.js/-/highlight.js-10.7.3.tgz
#!RemoteAsset:  sha256:b5ba1cfa593f6262c482c2cb34d5703a9f187b29aaaaf1dc045503ebdaceb673
Source70:       https://registry.npmjs.org/hosted-git-info/-/hosted-git-info-9.0.3.tgz
#!RemoteAsset:  sha256:498cf1c537eabe9bde84d6b07d87f67d63849f7a99c2e2bf98ea7c49af97a76d
Source71:       https://registry.npmjs.org/http-proxy-agent/-/http-proxy-agent-9.1.0.tgz
#!RemoteAsset:  sha256:960f89e8e5240882f64249d04a538421dd39d62ffacc138544647cc3251bc0e0
Source72:       https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-7.0.6.tgz
#!RemoteAsset:  sha256:456c4882dee0d43f9c75de2a3e77f1f5ac8b6be55bbb9e0c56bd00bd531d3c3c
Source73:       https://registry.npmjs.org/ignore/-/ignore-7.0.8.tgz
#!RemoteAsset:  sha256:47cfe872e088e28c53b736fef305324b57cc1cfc9f72a9b0f769f92731cb8359
Source74:       https://registry.npmjs.org/isexe/-/isexe-2.0.0.tgz
#!RemoteAsset:  sha256:8dd0d365fb49c0e7cc42d6a00df6fb2da9056fc24492094346fc34ecdbcf28ca
Source75:       https://registry.npmjs.org/jiti/-/jiti-2.7.0.tgz
#!RemoteAsset:  sha256:4c4f502953cfb36cfe1c6c4989676bf9b76899a253237fc0220814b88ff903b6
Source76:       https://registry.npmjs.org/json-bigint/-/json-bigint-1.0.0.tgz
#!RemoteAsset:  sha256:f6f34e4e453aca8753e9f644ad4fa297ae7011030bfff9e909bf34e31c4cc364
Source77:       https://registry.npmjs.org/json-schema-to-ts/-/json-schema-to-ts-3.1.1.tgz
#!RemoteAsset:  sha256:c8bc0cf9fbbdc9d2f1b6f3f97ab9c1f70130eec6b153f29fd69baa5a6aa8341d
Source78:       https://registry.npmjs.org/jwa/-/jwa-2.0.1.tgz
#!RemoteAsset:  sha256:ed3a5fb027f8ce1006c8e30a37e88e7cd49824d4873efca8765304b20fe92e12
Source79:       https://registry.npmjs.org/jws/-/jws-4.0.1.tgz
#!RemoteAsset:  sha256:68033e466773df7d52c9e59341bb729d83716cd920c56460395724456d646b26
Source80:       https://registry.npmjs.org/long/-/long-5.3.2.tgz
#!RemoteAsset:  sha256:b9426cfb1cb7625a5e5ba29d625a39bf786ef424d5d398372b3e623497a802d3
Source81:       https://registry.npmjs.org/lovely-mermaid/-/lovely-mermaid-0.3.3.tgz
#!RemoteAsset:  sha256:82d0c4c7ea2b6d4462e257e3c732828fa9616ad965a81fdbd0fb8f1d4280d34d
Source82:       https://registry.npmjs.org/lru-cache/-/lru-cache-11.6.0.tgz
#!RemoteAsset:  sha256:cef55476c7551e73e1a89118fa69fee9f7eef9960e9c774ad266e22ee966b994
Source83:       https://registry.npmjs.org/marked/-/marked-18.0.11.tgz
#!RemoteAsset:  sha256:ceb791f5040a7567be32f929317185d1e7045c50324c970910e7e8ee566ecd09
Source84:       https://registry.npmjs.org/marked-cjk-friendly/-/marked-cjk-friendly-0.1.2.tgz
#!RemoteAsset:  sha256:6c24296e1466adafd2c788925673b5f87e2b18b54483a6af2331a0dd031cf942
Source85:       https://registry.npmjs.org/minimatch/-/minimatch-11.0.13.tgz
#!RemoteAsset:  sha256:f6616e15e530ed552f9daa2d3ce71963947c6bc7c98c9b64fd3e673fd02622c6
Source86:       https://registry.npmjs.org/ms/-/ms-2.1.3.tgz
#!RemoteAsset:  sha256:eba234134890897807b85c2bc67cd32d0242eb9be1d1c62513797fdaab60c971
Source87:       https://registry.npmjs.org/node-domexception/-/node-domexception-1.0.0.tgz
#!RemoteAsset:  sha256:615af90e363f8f276b4b54f8e6c163cf3686dce1d8867dd7e52cbed4d38d2dab
Source88:       https://registry.npmjs.org/node-fetch/-/node-fetch-3.3.2.tgz
#!RemoteAsset:  sha256:7f1deacae8d17efc9c02622b032851c7e28e148b62b1da7747eb8b426ea4dba9
Source89:       https://registry.npmjs.org/openai/-/openai-7.59.0.tgz
#!RemoteAsset:  sha256:21112bb484de3120e9e85f1ebe6a66125ecfda48072ae48b0d202693337fb558
Source90:       https://registry.npmjs.org/p-retry/-/p-retry-4.6.2.tgz
#!RemoteAsset:  sha256:7c97db75aba1e8cb911b9ff349ddeae6153fd3b11fa3f3b772c1dd474ea9f8c8
Source91:       https://registry.npmjs.org/@types/retry/-/retry-0.12.0.tgz#/types-retry-0.12.0.tgz
#!RemoteAsset:  sha256:30eafeed6fdc25fb2ca24f34c37796d9f98f0bf5e156452b98a2c356762f6322
Source92:       https://registry.npmjs.org/partial-json/-/partial-json-0.1.7.tgz
#!RemoteAsset:  sha256:4b8999acb914830edcd3c5b8fec632b32c6bc759ac3edc86336f5a9e08ba7b92
Source93:       https://registry.npmjs.org/path-key/-/path-key-3.1.1.tgz
#!RemoteAsset:  sha256:fd78914ba57caecbedbb928fb369510b01fa32e1c0fbca7b63ca16623a7a8968
Source94:       https://registry.npmjs.org/proper-lockfile/-/proper-lockfile-4.1.2.tgz
#!RemoteAsset:  sha256:df61c6d197aadc6ab17b489103533bbb0223413558d4222411c162155c30b428
Source95:       https://registry.npmjs.org/retry/-/retry-0.12.0.tgz
#!RemoteAsset:  sha256:df0241b3046b505d27396da6eef107f14dffb108f77aa89cfd9611a928eb6dfe
Source96:       https://registry.npmjs.org/protobufjs/-/protobufjs-7.6.6.tgz
#!RemoteAsset:  sha256:6eec23d5d381a8b0ffafe91c19876d3a052e463618695981a7529f3a8bca1997
Source97:       https://registry.npmjs.org/proxy-agent-negotiate/-/proxy-agent-negotiate-1.1.0.tgz
#!RemoteAsset:  sha256:f1f4349f19a2d849e33ea0ae9bec2e7062b8839f4eceb17c9051ddbaa2720982
Source98:       https://registry.npmjs.org/quickjs-wasi/-/quickjs-wasi-3.6.2.tgz
#!RemoteAsset:  sha256:7521d8445e845475e888ccb7af473c4afb17aabafefe35a23371a8a8c79b8084
Source99:       https://registry.npmjs.org/retry/-/retry-0.13.1.tgz
#!RemoteAsset:  sha256:5d181804516c4a693a384272a7bd0e42d17e0d4b301ccfbe408669ccafdcb3e8
Source100:      https://registry.npmjs.org/safe-buffer/-/safe-buffer-5.2.1.tgz
#!RemoteAsset:  sha256:d85045d4300d7d57c891336b95df532e73f34c22ffcd222452b6d08b9d127d5d
Source101:      https://registry.npmjs.org/semver/-/semver-7.8.5.tgz
#!RemoteAsset:  sha256:9acba5bd18a51e9cdf5898380e4df63f803e1844def64ae1a46f88cff86d556e
Source102:      https://registry.npmjs.org/shebang-command/-/shebang-command-2.0.0.tgz
#!RemoteAsset:  sha256:fedbabaa6db26c6be0183f82777dfa852d59a62f8885de93bd32ebc28758958f
Source103:      https://registry.npmjs.org/shebang-regex/-/shebang-regex-3.0.0.tgz
#!RemoteAsset:  sha256:439623fa6aab91600615ec757eaa137fcab40d3b35dda38df7444c15678f20a8
Source104:      https://registry.npmjs.org/signal-exit/-/signal-exit-3.0.7.tgz
#!RemoteAsset:  sha256:d0bc8fec280c9e30ea3cbc876f44fe71d56f443aeca2bd2bdf745718308d4aed
Source105:      https://registry.npmjs.org/standardwebhooks/-/standardwebhooks-1.1.1.tgz
#!RemoteAsset:  sha256:f4c3968fd81eb7952e94860eb233558c820397d999149b6e2c689abaa34bc65c
Source106:      https://registry.npmjs.org/ts-algebra/-/ts-algebra-2.0.0.tgz
#!RemoteAsset:  sha256:66f635d5eeabae44807534976913a102cf615b9a045368359c9f79ae6ee2119e
Source107:      https://registry.npmjs.org/tslib/-/tslib-2.8.1.tgz
#!RemoteAsset:  sha256:5a288bcd3d68f44567de84b185e04d205ef7d5b53602846bc3db30fdd219dda3
Source108:      https://registry.npmjs.org/typebox/-/typebox-1.3.27.tgz
#!RemoteAsset:  sha256:26058cdb2174623666e823e6b44ccfef8d5c1955107f979b8083904b61a0ce6e
Source109:      https://registry.npmjs.org/undici/-/undici-8.12.4.tgz
#!RemoteAsset:  sha256:cfa1a9a5e18988850e548f4f6b629c58da32dc32bebb116e58ea301e516fd16d
Source110:      https://registry.npmjs.org/undici-types/-/undici-types-6.21.0.tgz
#!RemoteAsset:  sha256:1ee138d3dc0263ead35c40604da75d7d56c4fa0ef32dc2e3a7fbac10480ebb54
Source111:      https://registry.npmjs.org/web-streams-polyfill/-/web-streams-polyfill-3.3.3.tgz
#!RemoteAsset:  sha256:a13adf5fddeb769655edce551e81fbb11904b9c9be76d95e41da8c4c499d4edc
Source112:      https://registry.npmjs.org/which/-/which-2.0.2.tgz
#!RemoteAsset:  sha256:86236e8c3cc4fd2d136d413670efb5b105ebddfbda975f1143b8b0429d584ade
Source113:      https://registry.npmjs.org/ws/-/ws-8.23.1.tgz
#!RemoteAsset:  sha256:008fa204cb1ba700e0272ba045abbf09a6ffe63456e8146ba97cac6c2ad1ef91
Source114:      https://registry.npmjs.org/yaml/-/yaml-2.9.0.tgz
# Type declarations and the virtual terminal used by the TUI tests.
#!RemoteAsset:  sha256:d6c37fe984c0109897fa8ff89abfb9e5506a6642e088d87ac9b58d432f3977bd
Source115:      https://registry.npmjs.org/@types/cross-spawn/-/cross-spawn-6.0.6.tgz#/types-cross-spawn-6.0.6.tgz
#!RemoteAsset:  sha256:52cf892d18e9e81500cacd3c3d426e2c2ca7a7eb00aa876de922f7ed987a8ab1
Source116:      https://registry.npmjs.org/@types/hosted-git-info/-/hosted-git-info-3.0.5.tgz#/types-hosted-git-info-3.0.5.tgz
#!RemoteAsset:  sha256:2e61859d24d5427a2932781fcdc0c086380a86eaa29ae0403d6546e1c1944948
Source117:      https://registry.npmjs.org/@types/proper-lockfile/-/proper-lockfile-4.1.4.tgz#/types-proper-lockfile-4.1.4.tgz
#!RemoteAsset:  sha256:5e01f3e32811713bccfa1a5a98715870106c3c219cd2d8a8b7dc8321b2621abd
Source118:      https://registry.npmjs.org/@types/semver/-/semver-7.7.1.tgz#/types-semver-7.7.1.tgz
#!RemoteAsset:  sha256:b4f1f94f36255d9bf8ed3e04f7453385b0a23b21b0fa5978deda19dacb56c7f2
Source119:      https://registry.npmjs.org/@xterm/headless/-/headless-5.5.0.tgz
# Use the portable JavaScript compiler. TypeScript 7 requires a native executable.
#!RemoteAsset:  sha256:33cd0ee1beaa8c9e9d15a9da836c62ddea4c34a42d7c2d349dbc80d94165d22a
Source120:      https://registry.npmjs.org/typescript/-/typescript-6.0.3.tgz
# Load the XCB helper on Linux riscv64 and exercise its lazy loading.
Patch2000:      2000-tui-linux-riscv64.patch
# Use the TypeScript output directly for the CLI and RPC exports.
Patch2001:      2001-unbundled-entry-points.patch

# The autocomplete suite locates the system fd executable through which.
BuildRequires:  fd
BuildRequires:  nodejs >= 22.19.0
BuildRequires:  npm
BuildRequires:  pkgconfig(xcb)
BuildRequires:  which

Recommends:     git-core
Recommends:     npm
Recommends:     wl-clipboard

Requires:       bash
Requires:       fd
Requires:       nodejs >= 22.19.0
Requires:       ripgrep

%description
Pi is a terminal coding agent that can read and edit files, search a
project, and run shell commands. It supports interactive sessions,
scripting, multiple model providers, and user-defined extensions.

%prep
%autosetup -p1
# Keep the ARM64 ELF fixture for the upstream page alignment test only.
rm -rf packages/tui/native/linux/prebuilds/linux-$(node -p process.arch)
# Limit npm to the CLI workspace graph. Other apps pull in native bundlers.
mkdir deps
cp package.json package-lock.json deps/
for workspace in %{workspaces}; do
    cp --parents packages/$workspace/package.json deps/
done
export npm_config_offline=true npm_config_cache="$PWD/npm-cache" npm_config_update_notifier=false
npm cache add --ignore-scripts %{_sourcedir}/*.tgz
(cd deps && npm ci --workspace packages/coding-agent --omit=dev --omit=optional --omit=peer \
    --no-audit --no-fund --ignore-scripts --no-bin-links)

# Keep compiler and test packages separate from the runtime tree.
npm install --prefix build-tools --no-save --ignore-scripts --no-audit --no-fund \
    %{SOURCE45} %{SOURCE91} %{SOURCE110} %{SOURCE115} %{SOURCE116} %{SOURCE117} \
    %{SOURCE118} %{SOURCE119} %{SOURCE120}
cp -a deps/node_modules .
cp -a build-tools/node_modules/. node_modules/
cp -a deps/packages/ai/node_modules packages/ai/

%build
export npm_config_offline=true npm_config_update_notifier=false
# Avoid references to source maps that are not shipped.
sed -i '/"\(sourceMap\|inlineSources\|declarationMap\)"/d' tsconfig.base.json
node packages/ai/scripts/hydrate-model-catalog.ts %{SOURCE1}
npm run build -w packages/telemetry -w packages/schema -w packages/tui -w packages/codemode -w packages/mcp
npm run build:offline -w packages/ai
npm run build -w packages/agent
npm run build:unbundled -w packages/coding-agent

# The upstream native build strips symbols and disables stack protection.
%set_build_flags
native=packages/tui/native/linux
out=$native/prebuilds/linux-$(node -p process.arch)
mkdir -p "$out"
%{__cc} $CFLAGS -std=c11 -D_POSIX_C_SOURCE=200809L -pthread -fPIC -fvisibility=hidden \
    -shared "$native/src/linux-platform-x11.c" $LDFLAGS -Wl,-z,nodelete -lxcb -o "$out/linux-platform-x11.node"

%install
dest=%{buildroot}%{pi_dir}
mkdir -p "$dest/packages" %{buildroot}%{_bindir}
cp -a deps/node_modules "$dest/"
# Omit npm metadata, declarations and unused QuickJS WASI extensions.
rm -rf "$dest/node_modules/"{.package-lock.json,undici-types,quickjs-wasi/extensions}
find "$dest" -type d -name '@types' -prune -exec rm -rf {} +
for workspace in %{workspaces}; do
    cp -a --parents packages/$workspace/{dist,package.json} "$dest/"
done
cp -a --parents packages/ai/node_modules "$dest/"
# The private Node modules use compiled JavaScript at runtime.
# Keep extension examples outside this cleanup because Pi loads them as TypeScript.
find "$dest" -type f \( -name '*.map' -o -name '*.ts' -o -name '*.cts' -o -name '*.mts' \
    -o -name 'tsconfig*.json' -o -name '*.tsbuildinfo' \) -delete
find "$dest" -depth -type d -empty -delete
# These paths are resolved at runtime by the help and extension loaders.
cp -a packages/coding-agent/{README.md,CHANGELOG.md,docs,examples,schemas} "$dest/packages/coding-agent/"
# Exclude the unrelated demo with a precompiled third-party game engine.
rm -rf "$dest/packages/coding-agent/examples/extensions/doom-overlay"
native=native/linux/prebuilds/linux-$(node -p process.arch)/linux-platform-x11.node
install -Dpm0755 "packages/tui/$native" "$dest/packages/tui/$native"
find "$dest" -type f ! -name '*.node' -exec chmod 0644 {} +
for entry in "$dest"/packages/coding-agent/dist/{cli,rpc-entry}.js; do
    sed -i '1c#!%{_bindir}/node' "$entry"
    chmod 0755 "$entry"
done
ln -sr "$dest/packages/coding-agent/dist/cli.js" %{buildroot}%{_bindir}/pi

# Preserve notices from the private dependencies as RPM license files.
mkdir notices
(cd "$dest" && find . -type f \( -iname 'licen[cs]e*' -o -iname 'notice*' -o -iname 'copying*' -o -iname 'copyright*' \) \
    -exec cp --parents -t "$OLDPWD/notices" {} +)

%check
# Isolate test settings for offline checks.
export PI_OFFLINE=1
export HOME="$PWD/test-home"
mkdir -p "$HOME"
# Exercise terminal rendering and fd completion. The X11 suite also requires
# xclip, which is unavailable in openRuyi. Run the headless fixtures below.
(cd packages/tui && node --test test/*.test.ts)
# Test XCB property validation and worker cleanup without a display server.
fixtures=packages/tui/test/fixtures
%{__cc} -std=c11 -D_POSIX_C_SOURCE=200809L -pthread "$fixtures/clipboard-x11-test.c" \
    -lxcb -ldl -o x11-test
./x11-test metadata
%{__cc} -std=c11 -D_POSIX_C_SOURCE=200809L -pthread -shared -fPIC \
    "$fixtures/clipboard-worker-test.c" -ldl -Wl,-z,nodelete -o worker-test.node
for mode in concurrent process-exit worker-exit; do
    UV_THREADPOOL_SIZE=2 timeout 30 node "$fixtures/clipboard-worker-test.cjs" "$PWD/worker-test.node" "$mode"
done
# Exercise the SDK and CLI from the staged payload without access to dev dependencies.
dest=%{buildroot}%{pi_dir}
node --input-type=module -e "import { smokeTestCodingAgent } from './scripts/coding-agent-smoke.mjs'; smokeTestCodingAgent('$dest')"
# Verify a real offline response from the installed executable.
echo '{"id":"smoke","type":"get_state"}' | timeout 60 "$dest/packages/coding-agent/dist/rpc-entry.js" \
    --offline --no-session --no-extensions > rpc.jsonl
node -e 'const ok = require("node:fs").readFileSync("rpc.jsonl", "utf8").trim().split("\n").some((l) => { const m = JSON.parse(l); return m.id === "smoke" && m.type === "response" && m.command === "get_state" && m.success === true && m.data?.messageCount === 0; }); if (!ok) process.exit(1);'

# Load the native helper and both WebAssembly runtimes from the staged package.
(cd "$dest" && node -e "require('./packages/tui/native/linux/prebuilds/linux-' + process.arch + '/linux-platform-x11.node')" &&
    node -e "require('@silvia-odwyer/photon-node')" &&
    node -e "new WebAssembly.Module(require('fs').readFileSync(require.resolve('quickjs-wasi/quickjs.wasm')))")
ANTHROPIC_API_KEY=offline "$dest/packages/coding-agent/dist/cli.js" --list-models claude > models.txt
grep -q '^anthropic .*claude-' models.txt

%files
%license LICENSE notices
%{_bindir}/pi
%{pi_dir}

%changelog
%autochangelog
