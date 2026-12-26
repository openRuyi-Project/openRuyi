# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-acorn
Version:        8.19.2
Release:        %autorelease
Summary:        ECMAScript parser
License:        MIT
URL:            https://github.com/acornjs/acorn
VCS:            git:https://github.com/acornjs/acorn.git
#!RemoteAsset:  sha256:9009d0a7bb4e3b5d54fcb51d6eb8bc0b756e7768c3c2fc8520a35e452b79b43e
Source0:        https://registry.npmjs.org/acorn/-/acorn-8.19.2.tgz
Provides:       npm(acorn) = 8.19.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
ECMAScript parser

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/acorn/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/acorn/package.json

%files
%{_prefix}/lib/node_modules/acorn

%changelog
%autochangelog
