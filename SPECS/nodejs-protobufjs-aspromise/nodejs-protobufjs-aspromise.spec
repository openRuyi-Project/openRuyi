# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-aspromise
Version:        1.1.2
Release:        %autorelease
Summary:        Returns a promise from a node-style callback function.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:9c291b50e6f4b7c4ea8dfa75cd22e7ebff43cb1818a353a04b0890522995e4cd
Source0:        https://registry.npmjs.org/@protobufjs/aspromise/-/aspromise-1.1.2.tgz
Provides:       npm(@protobufjs/aspromise) = 1.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Returns a promise from a node-style callback function.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/aspromise/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/aspromise/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/aspromise

%changelog
%autochangelog
