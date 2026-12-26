# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-bundle-name
Version:        4.1.1
Release:        %autorelease
Summary:        Get bundle name from a bundle identifier (macOS): `com.apple.Safari` → `Safari`
License:        MIT
URL:            sindresorhus/bundle-name
VCS:            git:sindresorhus/bundle-name.git
#!RemoteAsset:  sha256:4219d50038720d8f72d4ce5b1d450c6cab1d7d7e73e3d321e223393826b7420a
Source0:        https://registry.npmjs.org/bundle-name/-/bundle-name-4.1.1.tgz
Provides:       npm(bundle-name) = 4.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(run-applescript) = 7.1.0
Requires:       npm(run-applescript) = 7.1.0

%description
Get bundle name from a bundle identifier (macOS): `com.apple.Safari` → `Safari`

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/bundle-name/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/bundle-name/package.json

%files
%{_prefix}/lib/node_modules/bundle-name

%changelog
%autochangelog
