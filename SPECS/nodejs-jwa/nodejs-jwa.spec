# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-jwa
Version:        2.0.2
Release:        %autorelease
Summary:        JWA implementation (supports all JWS algorithms)
License:        MIT
URL:            https://github.com/auth0/node-jwa
VCS:            git:https://github.com/auth0/node-jwa.git
#!RemoteAsset:  sha256:db3fb63daa57a97b2ebb54b010c4c110ad1fa46082aaaaca73b874cda8fd76f3
Source0:        https://registry.npmjs.org/jwa/-/jwa-2.0.2.tgz
Provides:       npm(jwa) = 2.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(buffer-equal-constant-time) = 1.0.1
BuildRequires:  npm(ecdsa-sig-formatter) = 1.0.11
BuildRequires:  npm(safe-buffer) = 5.2.1
Requires:       npm(buffer-equal-constant-time) = 1.0.1
Requires:       npm(ecdsa-sig-formatter) = 1.0.11
Requires:       npm(safe-buffer) = 5.2.1

%description
JWA implementation (supports all JWS algorithms)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/jwa/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/jwa/package.json

%files
%{_prefix}/lib/node_modules/jwa

%changelog
%autochangelog
