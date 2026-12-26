# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-parse-ms
Version:        4.0.0
Release:        %autorelease
Summary:        Parse milliseconds into an object
License:        MIT
URL:            sindresorhus/parse-ms
VCS:            git:sindresorhus/parse-ms.git
#!RemoteAsset:  sha256:88c58dcb0d165b53666b278017dcabb7144e97742fdbd4e5854a3047ba15ce7d
Source0:        https://registry.npmjs.org/parse-ms/-/parse-ms-4.0.0.tgz
Provides:       npm(parse-ms) = 4.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Parse milliseconds into an object

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/parse-ms/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/parse-ms/package.json

%files
%{_prefix}/lib/node_modules/parse-ms

%changelog
%autochangelog
