# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-eslint-community-regexpp
Version:        4.12.4
Release:        %autorelease
Summary:        Regular expression parser for ECMAScript.
License:        MIT
URL:            https://github.com/eslint-community/regexpp
VCS:            git:https://github.com/eslint-community/regexpp.git
#!RemoteAsset:  sha256:514501a1559b141008f306470418455bccff6b8c61bfeea0234b257afbd0c1bc
Source0:        https://registry.npmjs.org/@eslint-community/regexpp/-/regexpp-4.12.4.tgz
Provides:       npm(@eslint-community/regexpp) = 4.12.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Regular expression parser for ECMAScript.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@eslint-community
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@eslint-community/regexpp/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@eslint-community/regexpp/package.json

%files
%{_prefix}/lib/node_modules/@eslint-community/regexpp

%changelog
%autochangelog
