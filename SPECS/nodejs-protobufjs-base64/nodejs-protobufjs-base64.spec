# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-base64
Version:        1.1.2
Release:        %autorelease
Summary:        A minimal base64 implementation for number arrays.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:9c1e3bf8fb16b8c351c4a02d22e06d228775d9bc5c721b0cf5b7424dce86def6
Source0:        https://registry.npmjs.org/@protobufjs/base64/-/base64-1.1.2.tgz
Provides:       npm(@protobufjs/base64) = 1.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A minimal base64 implementation for number arrays.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/base64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/base64/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/base64

%changelog
%autochangelog
