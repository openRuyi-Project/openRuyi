# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-xml-builder
Version:        3.972.45
Release:        %autorelease
Summary:        XML utilities for the AWS SDK
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:c0c07119564bcbadb730000e0a2fff408c7895e88a0872138cac647528225861
Source0:        https://registry.npmjs.org/@aws-sdk/xml-builder/-/xml-builder-3.972.45.tgz
Provides:       npm(@aws-sdk/xml-builder) = 3.972.45
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
XML utilities for the AWS SDK

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/xml-builder/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/xml-builder/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/xml-builder

%changelog
%autochangelog
