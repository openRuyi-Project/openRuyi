# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-http-cache-semantics
Version:        4.3.0
Release:        %autorelease
Summary:        Parses Cache-Control and other headers. Helps building correct HTTP caches and proxies
License:        BSD-2-Clause
URL:            https://github.com/kornelski/http-cache-semantics
VCS:            git:https://github.com/kornelski/http-cache-semantics.git
#!RemoteAsset:  sha256:e4e983cbfbbfb0ed0c0655e5d66876057d57d2018635ae38d25b16e06f69e368
Source0:        https://registry.npmjs.org/http-cache-semantics/-/http-cache-semantics-4.3.0.tgz
Provides:       npm(http-cache-semantics) = 4.3.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Parses Cache-Control and other headers. Helps building correct HTTP caches and proxies

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/http-cache-semantics/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/http-cache-semantics/package.json

%files
%{_prefix}/lib/node_modules/http-cache-semantics

%changelog
%autochangelog
