# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-content-type
Version:        2.1.0
Release:        %autorelease
Summary:        Create and parse HTTP Content-Type header
License:        MIT
URL:            jshttp/content-type
VCS:            git:jshttp/content-type.git
#!RemoteAsset:  sha256:6fdd34be426719428182fe531529b3d004f4326cc215f89dac542cbc915ba78b
Source0:        https://registry.npmjs.org/content-type/-/content-type-2.1.0.tgz
Provides:       npm(content-type) = 2.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Create and parse HTTP Content-Type header

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/content-type/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/content-type/package.json

%files
%{_prefix}/lib/node_modules/content-type

%changelog
%autochangelog
