# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smithy-signature-v4
Version:        5.7.6
Release:        %autorelease
Summary:        A standalone implementation of the AWS Signature V4 request signing algorithm
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-typescript
VCS:            git:https://github.com/smithy-lang/smithy-typescript.git
#!RemoteAsset:  sha256:d30cd7cb4b82bb692468b6dba121bb9dbd0458835db9c2d146d189d462b61e29
Source0:        https://registry.npmjs.org/@smithy/signature-v4/-/signature-v4-5.7.6.tgz
Provides:       npm(@smithy/signature-v4) = 5.7.6
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
A standalone implementation of the AWS Signature V4 request signing algorithm

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@smithy
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@smithy/signature-v4/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@smithy/signature-v4/package.json

%files
%{_prefix}/lib/node_modules/@smithy/signature-v4

%changelog
%autochangelog
