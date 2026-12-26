# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-pkce-challenge
Version:        5.0.2
Release:        %autorelease
Summary:        Generate or verify a Proof Key for Code Exchange (PKCE) challenge pair
License:        MIT
URL:            https://github.com/crouchcd/pkce-challenge
VCS:            git:https://github.com/crouchcd/pkce-challenge.git
#!RemoteAsset:  sha256:690963ce447c0f64e112202d201bf50b380c4275a4dca072ae6438d7a370d89c
Source0:        https://registry.npmjs.org/pkce-challenge/-/pkce-challenge-5.0.2.tgz
Provides:       npm(pkce-challenge) = 5.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Generate or verify a Proof Key for Code Exchange (PKCE) challenge pair

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/pkce-challenge/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/pkce-challenge/package.json

%files
%{_prefix}/lib/node_modules/pkce-challenge

%changelog
%autochangelog
