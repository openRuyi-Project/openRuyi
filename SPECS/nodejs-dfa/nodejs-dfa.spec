# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-dfa
Version:        1.2.0
Release:        %autorelease
Summary:        A state machine compiler
License:        MIT
URL:            ssh://git@github.com/devongovett/dfa
VCS:            git:ssh://git@github.com/devongovett/dfa.git
#!RemoteAsset:  sha256:fae41a35b31ec54e330513dbed76cb76f1e5aec11e9cd2cc8ff93b46c67da48d
Source0:        https://registry.npmjs.org/dfa/-/dfa-1.2.0.tgz
Provides:       npm(dfa) = 1.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A state machine compiler

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/dfa/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/dfa/package.json

%files
%{_prefix}/lib/node_modules/dfa

%changelog
%autochangelog
