# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-setprototypeof
Version:        1.2.0
Release:        %autorelease
Summary:        A small polyfill for Object.setprototypeof
License:        ISC
URL:            https://github.com/wesleytodd/setprototypeof
VCS:            git:https://github.com/wesleytodd/setprototypeof.git
#!RemoteAsset:  sha256:5248cdafa970373c0f50a47bbd40d136d0c6ab06101d5eea3dc8c1123d142296
Source0:        https://registry.npmjs.org/setprototypeof/-/setprototypeof-1.2.0.tgz
Provides:       npm(setprototypeof) = 1.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A small polyfill for Object.setprototypeof

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/setprototypeof/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/setprototypeof/package.json

%files
%{_prefix}/lib/node_modules/setprototypeof

%changelog
%autochangelog
