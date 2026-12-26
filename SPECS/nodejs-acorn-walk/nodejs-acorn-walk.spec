# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-acorn-walk
Version:        8.3.5
Release:        %autorelease
Summary:        ECMAScript (ESTree) AST walker
License:        MIT
URL:            https://github.com/acornjs/acorn
VCS:            git:https://github.com/acornjs/acorn.git
#!RemoteAsset:  sha256:aa440e48229a5eb8c55cce2634171e914c93f561ec79e9239228b0a5e619d340
Source0:        https://registry.npmjs.org/acorn-walk/-/acorn-walk-8.3.5.tgz
Provides:       npm(acorn-walk) = 8.3.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(acorn) = 8.19.2
Requires:       npm(acorn) = 8.19.2

%description
ECMAScript (ESTree) AST walker

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/acorn-walk/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/acorn-walk/package.json

%files
%{_prefix}/lib/node_modules/acorn-walk

%changelog
%autochangelog
