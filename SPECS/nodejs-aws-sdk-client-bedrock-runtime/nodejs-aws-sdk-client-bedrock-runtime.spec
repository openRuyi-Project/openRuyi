# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-client-bedrock-runtime
Version:        3.1127.0
Release:        %autorelease
Summary:        AWS SDK for JavaScript Bedrock Runtime Client for Node.js, Browser and React Native
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:22df74990379eb5e4208cc47bf65efb8604b6c6d84f09ccb179d7814e17cb618
Source0:        https://registry.npmjs.org/@aws-sdk/client-bedrock-runtime/-/client-bedrock-runtime-3.1127.0.tgz
Provides:       npm(@aws-sdk/client-bedrock-runtime) = 3.1127.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/core) = 3.982.2
BuildRequires:  npm(@aws-sdk/credential-provider-node) = 3.972.82
BuildRequires:  npm(@aws-sdk/eventstream-handler-node) = 3.972.46
BuildRequires:  npm(@aws-sdk/middleware-eventstream) = 3.972.42
BuildRequires:  npm(@aws-sdk/middleware-websocket) = 3.972.73
BuildRequires:  npm(@aws-sdk/token-providers) = 3.1127.0
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/fetch-http-handler) = 5.8.1
BuildRequires:  npm(@smithy/node-http-handler) = 4.12.1
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/core) = 3.982.2
Requires:       npm(@aws-sdk/credential-provider-node) = 3.972.82
Requires:       npm(@aws-sdk/eventstream-handler-node) = 3.972.46
Requires:       npm(@aws-sdk/middleware-eventstream) = 3.972.42
Requires:       npm(@aws-sdk/middleware-websocket) = 3.972.73
Requires:       npm(@aws-sdk/token-providers) = 3.1127.0
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/fetch-http-handler) = 5.8.1
Requires:       npm(@smithy/node-http-handler) = 4.12.1
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
AWS SDK for JavaScript Bedrock Runtime Client for Node.js, Browser and React Native

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/client-bedrock-runtime/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk
ln -s %{_prefix}/lib/node_modules/aws-sdk-token-providers-3.1127.0 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/token-providers
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@smithy
ln -s %{_prefix}/lib/node_modules/smithy-node-http-handler-4.12.1 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@smithy/node-http-handler

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/client-bedrock-runtime/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/client-bedrock-runtime

%changelog
%autochangelog
