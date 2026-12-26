# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-debug-2.6.9
Version:        2.6.9
Release:        %autorelease
Summary:        small debugging utility
License:        MIT
URL:            https://github.com/visionmedia/debug
VCS:            git:https://github.com/visionmedia/debug.git
#!RemoteAsset:  sha256:0fab2d6c617480da0a0a7df60b789bd08348b87b9e0a2ddc31e07e9b414d56e5
Source0:        https://registry.npmjs.org/debug/-/debug-2.6.9.tgz
Provides:       npm(debug) = 2.6.9
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(ms) = 2.0.0
Requires:       npm(ms) = 2.0.0

%description
small debugging utility

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/debug-2.6.9/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/debug-2.6.9/node_modules
ln -s %{_prefix}/lib/node_modules/ms-2.0.0 %{buildroot}%{_prefix}/lib/node_modules/debug-2.6.9/node_modules/ms

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/debug-2.6.9/package.json

%files
%{_prefix}/lib/node_modules/debug-2.6.9

%changelog
%autochangelog
