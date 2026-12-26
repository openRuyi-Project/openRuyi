# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-saxes
Version:        6.0.0
Release:        %autorelease
Summary:        An evented streaming XML parser in JavaScript
License:        ISC
URL:            https://github.com/lddubeau/saxes
VCS:            git:https://github.com/lddubeau/saxes.git
#!RemoteAsset:  sha256:a978bc009fd10e4ca5bbb09d926e5af22a383e4f0e6c24e97713927990b5338e
Source0:        https://registry.npmjs.org/saxes/-/saxes-6.0.0.tgz
Provides:       npm(saxes) = 6.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(xmlchars) = 2.2.0
Requires:       npm(xmlchars) = 2.2.0

%description
An evented streaming XML parser in JavaScript

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/saxes/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/saxes/package.json

%files
%{_prefix}/lib/node_modules/saxes

%changelog
%autochangelog
