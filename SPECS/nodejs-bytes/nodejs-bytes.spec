# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-bytes
Version:        3.1.2
Release:        %autorelease
Summary:        Utility to parse a string bytes to bytes and vice-versa
License:        MIT
URL:            visionmedia/bytes.js
VCS:            git:visionmedia/bytes.js.git
#!RemoteAsset:  sha256:838ddb9a45583d3b8ffe8f3dfe0e3154c364314b0e6c42d073888a9d01602fee
Source0:        https://registry.npmjs.org/bytes/-/bytes-3.1.2.tgz
Provides:       npm(bytes) = 3.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Utility to parse a string bytes to bytes and vice-versa

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/bytes/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/bytes/package.json

%files
%{_prefix}/lib/node_modules/bytes

%changelog
%autochangelog
