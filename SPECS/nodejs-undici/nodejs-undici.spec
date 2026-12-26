# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-undici
Version:        8.12.4
Release:        %autorelease
Summary:        An HTTP/1.1 client, written from scratch for Node.js
License:        MIT
URL:            https://github.com/nodejs/undici
VCS:            git:https://github.com/nodejs/undici.git
#!RemoteAsset:  sha256:123729f565ddb7a81985c39bcb03f2f6a7a1328f73b854f4c6e6d3c7564470db
Source0:        https://registry.npmjs.org/undici/-/undici-8.12.4.tgz
Provides:       npm(undici) = 8.12.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
An HTTP/1.1 client, written from scratch for Node.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/undici/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/undici/package.json

%files
%{_prefix}/lib/node_modules/undici

%changelog
%autochangelog
