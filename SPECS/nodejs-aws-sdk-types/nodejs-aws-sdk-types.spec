# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-types
Version:        3.975.2
Release:        %autorelease
Summary:        Types for the AWS SDK
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:69a62a12b3b8b5b8d97a14b2bfd98b870a527e57da513a5c61d5fb442fecb6fa
Source0:        https://registry.npmjs.org/@aws-sdk/types/-/types-3.975.2.tgz
Provides:       npm(@aws-sdk/types) = 3.975.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
Types for the AWS SDK

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/types/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/types/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/types

%changelog
%autochangelog
