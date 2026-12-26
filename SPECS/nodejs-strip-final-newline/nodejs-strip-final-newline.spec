# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-strip-final-newline
Version:        4.0.0
Release:        %autorelease
Summary:        Strip the final newline character from a string or Uint8Array
License:        MIT
URL:            sindresorhus/strip-final-newline
VCS:            git:sindresorhus/strip-final-newline.git
#!RemoteAsset:  sha256:09e57e45aa75d000894e9a1bc8a91bf5d5deb2d53368cd1e8ed6ccfb3d181f1e
Source0:        https://registry.npmjs.org/strip-final-newline/-/strip-final-newline-4.0.0.tgz
Provides:       npm(strip-final-newline) = 4.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Strip the final newline character from a string or Uint8Array

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/strip-final-newline/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/strip-final-newline/package.json

%files
%{_prefix}/lib/node_modules/strip-final-newline

%changelog
%autochangelog
