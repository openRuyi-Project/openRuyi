# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-fast-uri
Version:        3.1.9
Release:        %autorelease
Summary:        Dependency-free RFC 3986 URI toolbox
License:        BSD-3-Clause
URL:            https://github.com/fastify/fast-uri
VCS:            git:https://github.com/fastify/fast-uri.git
#!RemoteAsset:  sha256:c68553bab50c8285f78b0ed691200557e71894d68d232bb2cb563fd60a99513a
Source0:        https://registry.npmjs.org/fast-uri/-/fast-uri-3.1.9.tgz
Provides:       npm(fast-uri) = 3.1.9
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Dependency-free RFC 3986 URI toolbox

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/fast-uri/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/fast-uri/package.json

%files
%{_prefix}/lib/node_modules/fast-uri

%changelog
%autochangelog
