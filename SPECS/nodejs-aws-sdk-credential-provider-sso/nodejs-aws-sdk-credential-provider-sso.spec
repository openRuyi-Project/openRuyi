# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-credential-provider-sso
Version:        3.974.2
Release:        %autorelease
Summary:        AWS credential provider that exchanges a resolved SSO login token file for temporary AWS credentials
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:5397b04169f5d2e66b3f3d258b9f4bedf38309861d367ec3fbf648c061354daa
Source0:        https://registry.npmjs.org/@aws-sdk/credential-provider-sso/-/credential-provider-sso-3.974.2.tgz
Provides:       npm(@aws-sdk/credential-provider-sso) = 3.974.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/core) = 3.982.2
BuildRequires:  npm(@aws-sdk/nested-clients) = 3.998.10
BuildRequires:  npm(@aws-sdk/token-providers) = 3.1197.0
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/core) = 3.982.2
Requires:       npm(@aws-sdk/nested-clients) = 3.998.10
Requires:       npm(@aws-sdk/token-providers) = 3.1197.0
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
AWS credential provider that exchanges a resolved SSO login token file for temporary AWS credentials

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-sso/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-sso/node_modules/@aws-sdk
ln -s %{_prefix}/lib/node_modules/aws-sdk-token-providers-3.1197.0 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-sso/node_modules/@aws-sdk/token-providers

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-sso/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-sso

%changelog
%autochangelog
