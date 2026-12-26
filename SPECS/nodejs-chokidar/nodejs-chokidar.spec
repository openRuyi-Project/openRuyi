# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-chokidar
Version:        5.0.0
Release:        %autorelease
Summary:        Minimal and efficient cross-platform file watching library
License:        MIT
URL:            https://github.com/paulmillr/chokidar
VCS:            git:https://github.com/paulmillr/chokidar.git
#!RemoteAsset:  sha256:464f064c2051de8ed50641c0f2a0b5d002e38555518340deb2ee3d5c940abcab
Source0:        https://registry.npmjs.org/chokidar/-/chokidar-5.0.0.tgz
Provides:       npm(chokidar) = 5.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(readdirp) = 5.1.1
Requires:       npm(readdirp) = 5.1.1

%description
Minimal and efficient cross-platform file watching library

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/chokidar/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/chokidar/package.json

%files
%{_prefix}/lib/node_modules/chokidar

%changelog
%autochangelog
