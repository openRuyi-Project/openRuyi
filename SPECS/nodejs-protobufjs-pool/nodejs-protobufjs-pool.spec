# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-pool
Version:        1.1.0
Release:        %autorelease
Summary:        A general purpose buffer pool.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:2fcdbf28a5ca6aa8b9a4d09099ff01fed087daee87194b7fa3b23f956167a091
Source0:        https://registry.npmjs.org/@protobufjs/pool/-/pool-1.1.0.tgz
Provides:       npm(@protobufjs/pool) = 1.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A general purpose buffer pool.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/pool/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/pool/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/pool

%changelog
%autochangelog
