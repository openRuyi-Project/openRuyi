# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-babel-runtime
Version:        7.29.20
Release:        %autorelease
Summary:        babel's modular runtime helpers
License:        MIT
URL:            https://github.com/babel/babel
VCS:            git:https://github.com/babel/babel.git
#!RemoteAsset:  sha256:e3012e0b2e80791370c91889f6eac0ca9ac0231748cb0eea43c58c1a1f0456ff
Source0:        https://registry.npmjs.org/@babel/runtime/-/runtime-7.29.20.tgz
Provides:       npm(@babel/runtime) = 7.29.20
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
babel's modular runtime helpers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@babel
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@babel/runtime/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@babel/runtime/package.json

%files
%{_prefix}/lib/node_modules/@babel/runtime

%changelog
%autochangelog
