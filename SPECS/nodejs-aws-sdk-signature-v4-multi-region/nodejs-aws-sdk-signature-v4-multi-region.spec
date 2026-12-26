# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-signature-v4-multi-region
Version:        3.996.53
Release:        %autorelease
Summary:        @aws-sdk/signature-v4-multi-region
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:aaea5cbd98e4762aaaed2216a947b0872af5cb5d9c5c22d1beb83a3f4e559c2d
Source0:        https://registry.npmjs.org/@aws-sdk/signature-v4-multi-region/-/signature-v4-multi-region-3.996.53.tgz
Provides:       npm(@aws-sdk/signature-v4-multi-region) = 3.996.53
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/signature-v4) = 5.7.6
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/signature-v4) = 5.7.6
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
@aws-sdk/signature-v4-multi-region

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/signature-v4-multi-region/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/signature-v4-multi-region/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/signature-v4-multi-region

%changelog
%autochangelog
