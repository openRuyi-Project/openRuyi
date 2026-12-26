# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-path
Version:        1.1.2
Release:        %autorelease
Summary:        A minimal path module to resolve Unix, Windows and URL paths alike.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:96e866f9afba086a031401af682a6e50f3ec612141c501530f2c9dd1d25da50f
Source0:        https://registry.npmjs.org/@protobufjs/path/-/path-1.1.2.tgz
Provides:       npm(@protobufjs/path) = 1.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A minimal path module to resolve Unix, Windows and URL paths alike.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/path/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/path/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/path

%changelog
%autochangelog
