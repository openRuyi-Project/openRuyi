# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-codegen
Version:        2.0.5
Release:        %autorelease
Summary:        A minimalistic code generation utility.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:0a445c039fd4f0e00591ee0c0e1919a3d78d5f9210fbf0cd909c0e1b046d817f
Source0:        https://registry.npmjs.org/@protobufjs/codegen/-/codegen-2.0.5.tgz
Provides:       npm(@protobufjs/codegen) = 2.0.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A minimalistic code generation utility.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/codegen/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/codegen/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/codegen

%changelog
%autochangelog
