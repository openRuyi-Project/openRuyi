# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-credential-provider-node
Version:        3.972.82
Release:        %autorelease
Summary:        AWS credential provider that sources credentials from a Node.JS environment.
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:46dd1caa8eb0f388e3080c25617feb1cb92fe5dbf7ad9c8f43f8d6b2a1656b71
Source0:        https://registry.npmjs.org/@aws-sdk/credential-provider-node/-/credential-provider-node-3.972.82.tgz
Provides:       npm(@aws-sdk/credential-provider-node) = 3.972.82
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/credential-provider-env) = 3.972.91
BuildRequires:  npm(@aws-sdk/credential-provider-http) = 3.973.2
BuildRequires:  npm(@aws-sdk/credential-provider-ini) = 3.974.2
BuildRequires:  npm(@aws-sdk/credential-provider-process) = 3.972.91
BuildRequires:  npm(@aws-sdk/credential-provider-sso) = 3.974.2
BuildRequires:  npm(@aws-sdk/credential-provider-web-identity) = 3.973.2
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/credential-provider-imds) = 4.6.0
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/credential-provider-env) = 3.972.91
Requires:       npm(@aws-sdk/credential-provider-http) = 3.973.2
Requires:       npm(@aws-sdk/credential-provider-ini) = 3.974.2
Requires:       npm(@aws-sdk/credential-provider-process) = 3.972.91
Requires:       npm(@aws-sdk/credential-provider-sso) = 3.974.2
Requires:       npm(@aws-sdk/credential-provider-web-identity) = 3.973.2
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/credential-provider-imds) = 4.6.0
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
AWS credential provider that sources credentials from a Node.JS environment.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-node/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-node/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-node

%changelog
%autochangelog
