# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-core
Version:        3.982.2
Release:        %autorelease
Summary:        Core functions & classes shared by multiple AWS SDK clients.
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:10f9c2b2522f9d136bde0edc60d0c7a8f2e849d566ed6aa4dfff79d81c1b3d77
Source0:        https://registry.npmjs.org/@aws-sdk/core/-/core-3.982.2.tgz
Provides:       npm(@aws-sdk/core) = 3.982.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@aws-sdk/xml-builder) = 3.972.45
BuildRequires:  npm(@aws/lambda-invoke-store) = 0.3.0
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/signature-v4) = 5.7.6
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(bowser) = 2.15.1
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@aws-sdk/xml-builder) = 3.972.45
Requires:       npm(@aws/lambda-invoke-store) = 0.3.0
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/signature-v4) = 5.7.6
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(bowser) = 2.15.1
Requires:       npm(tslib) = 2.9.1

%description
Core functions & classes shared by multiple AWS SDK clients.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/core/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/core/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/core

%changelog
%autochangelog
