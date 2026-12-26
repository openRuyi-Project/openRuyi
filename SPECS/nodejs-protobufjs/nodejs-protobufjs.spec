# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs
Version:        7.6.6
Release:        %autorelease
Summary:        Protocol Buffers for JavaScript (& TypeScript).
License:        BSD-3-Clause
URL:            protobufjs/protobuf.js
VCS:            git:protobufjs/protobuf.js.git
#!RemoteAsset:  sha256:1d46553d3670d730a91c0d7004585933f483065f726ffcd4cb94575a0025e1da
Source0:        https://registry.npmjs.org/protobufjs/-/protobufjs-7.6.6.tgz
Provides:       npm(protobufjs) = 7.6.6
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@protobufjs/aspromise) = 1.1.2
BuildRequires:  npm(@protobufjs/base64) = 1.1.2
BuildRequires:  npm(@protobufjs/codegen) = 2.0.5
BuildRequires:  npm(@protobufjs/eventemitter) = 1.1.1
BuildRequires:  npm(@protobufjs/fetch) = 1.1.1
BuildRequires:  npm(@protobufjs/float) = 1.0.2
BuildRequires:  npm(@protobufjs/path) = 1.1.2
BuildRequires:  npm(@protobufjs/pool) = 1.1.0
BuildRequires:  npm(@protobufjs/utf8) = 1.1.2
BuildRequires:  npm(@types/node) = 26.6.12
BuildRequires:  npm(long) = 5.3.2
Requires:       npm(@protobufjs/aspromise) = 1.1.2
Requires:       npm(@protobufjs/base64) = 1.1.2
Requires:       npm(@protobufjs/codegen) = 2.0.5
Requires:       npm(@protobufjs/eventemitter) = 1.1.1
Requires:       npm(@protobufjs/fetch) = 1.1.1
Requires:       npm(@protobufjs/float) = 1.0.2
Requires:       npm(@protobufjs/path) = 1.1.2
Requires:       npm(@protobufjs/pool) = 1.1.0
Requires:       npm(@protobufjs/utf8) = 1.1.2
Requires:       npm(@types/node) = 26.6.12
Requires:       npm(long) = 5.3.2

%description
Protocol Buffers for JavaScript (& TypeScript).

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/protobufjs/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/protobufjs/package.json

%files
%{_prefix}/lib/node_modules/protobufjs

%changelog
%autochangelog
