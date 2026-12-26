# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-types-http-cache-semantics
Version:        4.2.0
Release:        %autorelease
Summary:        TypeScript definitions for http-cache-semantics
License:        MIT
URL:            https://github.com/DefinitelyTyped/DefinitelyTyped
VCS:            git:https://github.com/DefinitelyTyped/DefinitelyTyped.git
#!RemoteAsset:  sha256:9a40dc198417a2477b52bba281025a455c9ba31dfbff0761c99fbf28b0791cbf
Source0:        https://registry.npmjs.org/@types/http-cache-semantics/-/http-cache-semantics-4.2.0.tgz
Provides:       npm(@types/http-cache-semantics) = 4.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
TypeScript definitions for http-cache-semantics

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@types
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@types/http-cache-semantics/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@types/http-cache-semantics/package.json

%files
%{_prefix}/lib/node_modules/@types/http-cache-semantics

%changelog
%autochangelog
