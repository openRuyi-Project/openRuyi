# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-npm-run-path
Version:        6.0.0
Release:        %autorelease
Summary:        Get your PATH prepended with locally installed binaries
License:        MIT
URL:            sindresorhus/npm-run-path
VCS:            git:sindresorhus/npm-run-path.git
#!RemoteAsset:  sha256:acc22ec3f730eb1c7d3645251dad6f300698131a99422bea9ada5b28393869e7
Source0:        https://registry.npmjs.org/npm-run-path/-/npm-run-path-6.0.0.tgz
Provides:       npm(npm-run-path) = 6.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(path-key) = 4.0.0
BuildRequires:  npm(unicorn-magic) = 0.3.0
Requires:       npm(path-key) = 4.0.0
Requires:       npm(unicorn-magic) = 0.3.0

%description
Get your PATH prepended with locally installed binaries

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/npm-run-path/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/npm-run-path/node_modules
ln -s %{_prefix}/lib/node_modules/path-key-4.0.0 %{buildroot}%{_prefix}/lib/node_modules/npm-run-path/node_modules/path-key

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/npm-run-path/package.json

%files
%{_prefix}/lib/node_modules/npm-run-path

%changelog
%autochangelog
