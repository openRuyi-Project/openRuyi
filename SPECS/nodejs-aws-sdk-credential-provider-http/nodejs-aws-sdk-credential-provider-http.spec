# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-credential-provider-http
Version:        3.973.2
Release:        %autorelease
Summary:        AWS credential provider for containers and HTTP sources
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:24ee7709e58b7e219c0db5ee7e862cf89eb0e6879972c49bb5fb18d679d725c8
Source0:        https://registry.npmjs.org/@aws-sdk/credential-provider-http/-/credential-provider-http-3.973.2.tgz
Provides:       npm(@aws-sdk/credential-provider-http) = 3.973.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/core) = 3.982.2
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/fetch-http-handler) = 5.8.1
BuildRequires:  npm(@smithy/node-http-handler) = 4.14.2
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/core) = 3.982.2
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/fetch-http-handler) = 5.8.1
Requires:       npm(@smithy/node-http-handler) = 4.14.2
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
AWS credential provider for containers and HTTP sources

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-http/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-http/node_modules/@smithy
ln -s %{_prefix}/lib/node_modules/smithy-node-http-handler-4.14.2 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-http/node_modules/@smithy/node-http-handler

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-http/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/credential-provider-http

%changelog
%autochangelog
