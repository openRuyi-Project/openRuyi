# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-utf8
Version:        1.1.2
Release:        %autorelease
Summary:        A minimal UTF8 implementation for number arrays.
License:        BSD-3-Clause
URL:            https://github.com/protobufjs/protobuf.js
VCS:            git:https://github.com/protobufjs/protobuf.js.git
#!RemoteAsset:  sha256:ccf0e91705b93445931b16daec6fe1895e0e347c752f35a26eec3bcc26ba4de0
Source0:        https://registry.npmjs.org/@protobufjs/utf8/-/utf8-1.1.2.tgz
Provides:       npm(@protobufjs/utf8) = 1.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A minimal UTF8 implementation for number arrays.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/utf8/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/utf8/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/utf8

%changelog
%autochangelog
