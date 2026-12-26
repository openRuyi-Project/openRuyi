# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-jose
Version:        6.3.1
Release:        %autorelease
Summary:        JWA, JWS, JWE, JWT, JWK, JWKS for Node.js, Browser, Cloudflare Workers, Deno, Bun, and other Web-interoperable runtimes
License:        MIT
URL:            panva/jose
VCS:            git:panva/jose.git
#!RemoteAsset:  sha256:9724e083075ac685b8d1075cc633febb0d9b34d34f90b1dff6d84af1f0ca5bb6
Source0:        https://registry.npmjs.org/jose/-/jose-6.3.1.tgz
Provides:       npm(jose) = 6.3.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
JWA, JWS, JWE, JWT, JWK, JWKS for Node.js, Browser, Cloudflare Workers, Deno, Bun, and other Web-interoperable runtimes

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/jose/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/jose/package.json

%files
%{_prefix}/lib/node_modules/jose

%changelog
%autochangelog
