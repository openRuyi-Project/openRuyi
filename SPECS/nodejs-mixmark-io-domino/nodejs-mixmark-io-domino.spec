# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-mixmark-io-domino
Version:        2.3.0
Release:        %autorelease
Summary:        Server-side DOM implementation based on Mozilla's dom.js
License:        (BSD-2-Clause AND MIT)
URL:            https://github.com/mixmark-io/domino
VCS:            git:https://github.com/mixmark-io/domino.git
#!RemoteAsset:  sha256:00613489621b36e9aaf79006a4448146ef299bf08f84e5563c168680f4e515bd
Source0:        https://registry.npmjs.org/@mixmark-io/domino/-/domino-2.3.0.tgz
Provides:       npm(@mixmark-io/domino) = 2.3.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Server-side DOM implementation based on Mozilla's dom.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@mixmark-io
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@mixmark-io/domino/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@mixmark-io/domino/package.json

%files
%{_prefix}/lib/node_modules/@mixmark-io/domino

%changelog
%autochangelog
