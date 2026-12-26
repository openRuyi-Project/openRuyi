# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-picocolors
Version:        1.1.1
Release:        %autorelease
Summary:        The tiniest and the fastest library for terminal output formatting with ANSI colors
License:        ISC
URL:            alexeyraspopov/picocolors
VCS:            git:alexeyraspopov/picocolors.git
#!RemoteAsset:  sha256:cf4cdf81f07784e81a1f8a3b960d04cc856190f722f6f75f1d0db687468f5a82
Source0:        https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz
Provides:       npm(picocolors) = 1.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
The tiniest and the fastest library for terminal output formatting with ANSI colors

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/picocolors/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/picocolors/package.json

%files
%{_prefix}/lib/node_modules/picocolors

%changelog
%autochangelog
