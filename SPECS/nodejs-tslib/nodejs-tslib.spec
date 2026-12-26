# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-tslib
Version:        2.9.1
Release:        %autorelease
Summary:        Runtime library for TypeScript helper functions
License:        0BSD
URL:            https://github.com/Microsoft/tslib
VCS:            git:https://github.com/Microsoft/tslib.git
#!RemoteAsset:  sha256:9da8ddec43e8de9f9d4ed942ee3a0d4a71501ba18f1f8111d7c51e17c9955e0b
Source0:        https://registry.npmjs.org/tslib/-/tslib-2.9.1.tgz
Provides:       npm(tslib) = 2.9.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Runtime library for TypeScript helper functions

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/tslib/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/tslib/package.json

%files
%{_prefix}/lib/node_modules/tslib

%changelog
%autochangelog
