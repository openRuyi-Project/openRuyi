# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smithy-types
Version:        4.21.0
Release:        %autorelease
Summary:        @smithy/types
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-typescript
VCS:            git:https://github.com/smithy-lang/smithy-typescript.git
#!RemoteAsset:  sha256:83df05b2e21f7218e085dfdcb0d34e74070e332a71d6f389097f09e2a46806e7
Source0:        https://registry.npmjs.org/@smithy/types/-/types-4.21.0.tgz
Provides:       npm(@smithy/types) = 4.21.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(tslib) = 2.9.1

%description
@smithy/types

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@smithy
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@smithy/types/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@smithy/types/package.json

%files
%{_prefix}/lib/node_modules/@smithy/types

%changelog
%autochangelog
