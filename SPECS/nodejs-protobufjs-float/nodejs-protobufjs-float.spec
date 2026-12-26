# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-float
Version:        1.0.2
Release:        %autorelease
Summary:        Reads / writes floats / doubles from / to buffers in both modern and ancient browsers.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:71a9f31c3bcad8b43f6d8b0d304f4c8cd52da002575e11ac78fab7b6c88fa99c
Source0:        https://registry.npmjs.org/@protobufjs/float/-/float-1.0.2.tgz
Provides:       npm(@protobufjs/float) = 1.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Reads / writes floats / doubles from / to buffers in both modern and ancient browsers.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/float/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/float/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/float

%changelog
%autochangelog
