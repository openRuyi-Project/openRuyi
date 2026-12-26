# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-escape-html
Version:        1.0.3
Release:        %autorelease
Summary:        Escape string for use in HTML
License:        MIT
URL:            component/escape-html
VCS:            git:component/escape-html.git
#!RemoteAsset:  sha256:e66a03baba189b204a992a61065bbaccc99b71c4d39574298e285763d0bcc54e
Source0:        https://registry.npmjs.org/escape-html/-/escape-html-1.0.3.tgz
Provides:       npm(escape-html) = 1.0.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Escape string for use in HTML

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/escape-html/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/escape-html/package.json

%files
%{_prefix}/lib/node_modules/escape-html

%changelog
%autochangelog
