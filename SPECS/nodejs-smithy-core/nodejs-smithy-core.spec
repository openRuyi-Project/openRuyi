# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smithy-core
Version:        3.43.3
Release:        %autorelease
Summary:        @smithy/core
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-typescript
VCS:            git:https://github.com/smithy-lang/smithy-typescript.git
#!RemoteAsset:  sha256:c00d07416db08bbf6b49eb6f2259aad070cbb62080813aea2d16f79d13435f8d
Source0:        https://registry.npmjs.org/@smithy/core/-/core-3.43.3.tgz
Provides:       npm(@smithy/core) = 3.43.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
@smithy/core

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@smithy
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@smithy/core/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@smithy/core/package.json

%files
%{_prefix}/lib/node_modules/@smithy/core

%changelog
%autochangelog
