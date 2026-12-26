# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-middleware-websocket
Version:        3.972.73
Release:        %autorelease
Summary:        @aws-sdk/middleware-websocket
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:b09a2e0981d9e30d07576ce1c6cb0e256bd8fd1dbf398c7484e1f174d74bfbee
Source0:        https://registry.npmjs.org/@aws-sdk/middleware-websocket/-/middleware-websocket-3.972.73.tgz
Provides:       npm(@aws-sdk/middleware-websocket) = 3.972.73
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/core) = 3.982.2
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/fetch-http-handler) = 5.8.1
BuildRequires:  npm(@smithy/signature-v4) = 5.7.6
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/core) = 3.982.2
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/fetch-http-handler) = 5.8.1
Requires:       npm(@smithy/signature-v4) = 5.7.6
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
@aws-sdk/middleware-websocket

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/middleware-websocket/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/middleware-websocket/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/middleware-websocket

%changelog
%autochangelog
