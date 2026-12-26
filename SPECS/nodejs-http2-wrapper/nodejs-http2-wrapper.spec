# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-http2-wrapper
Version:        2.2.4
Release:        %autorelease
Summary:        HTTP2 client, just with the familiar `https` API
License:        MIT
URL:            https://github.com/szmarczak/http2-wrapper
VCS:            git:https://github.com/szmarczak/http2-wrapper.git
#!RemoteAsset:  sha256:36072efc0848dd8bcdb22418f3a0e2cf0608dd2645aa0ee33fc3845024454749
Source0:        https://registry.npmjs.org/http2-wrapper/-/http2-wrapper-2.2.4.tgz
Provides:       npm(http2-wrapper) = 2.2.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(quick-lru) = 5.1.1
BuildRequires:  npm(resolve-alpn) = 1.2.1
Requires:       npm(quick-lru) = 5.1.1
Requires:       npm(resolve-alpn) = 1.2.1

%description
HTTP2 client, just with the familiar `https` API

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/http2-wrapper/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/http2-wrapper/package.json

%files
%{_prefix}/lib/node_modules/http2-wrapper

%changelog
%autochangelog
