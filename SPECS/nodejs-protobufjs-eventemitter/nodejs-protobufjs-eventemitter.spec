# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-eventemitter
Version:        1.1.1
Release:        %autorelease
Summary:        A minimal event emitter.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:1eec9773e38942eb33f7f43d3ff6c57728bd9c61ab1fe01dda15476e1dfea69b
Source0:        https://registry.npmjs.org/@protobufjs/eventemitter/-/eventemitter-1.1.1.tgz
Provides:       npm(@protobufjs/eventemitter) = 1.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A minimal event emitter.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/eventemitter/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/eventemitter/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/eventemitter

%changelog
%autochangelog
