# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-nested-clients
Version:        3.998.10
Release:        %autorelease
Summary:        Nested clients for AWS SDK packages.
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:4fae6ddd56c05f752df5083de363c690c113264c179149d8aaeb6e42b11e381e
Source0:        https://registry.npmjs.org/@aws-sdk/nested-clients/-/nested-clients-3.998.10.tgz
Provides:       npm(@aws-sdk/nested-clients) = 3.998.10
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/core) = 3.982.2
BuildRequires:  npm(@aws-sdk/signature-v4-multi-region) = 3.996.53
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/fetch-http-handler) = 5.8.1
BuildRequires:  npm(@smithy/node-http-handler) = 4.14.2
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/core) = 3.982.2
Requires:       npm(@aws-sdk/signature-v4-multi-region) = 3.996.53
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/fetch-http-handler) = 5.8.1
Requires:       npm(@smithy/node-http-handler) = 4.14.2
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
Nested clients for AWS SDK packages.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/nested-clients/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/nested-clients/node_modules/@smithy
ln -s %{_prefix}/lib/node_modules/smithy-node-http-handler-4.14.2 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/nested-clients/node_modules/@smithy/node-http-handler

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/nested-clients/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/nested-clients

%changelog
%autochangelog
