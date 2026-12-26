# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-debug-4.4.3
Version:        4.4.3
Release:        %autorelease
Summary:        Lightweight debugging utility for Node.js and the browser
License:        MIT
URL:            https://github.com/debug-js/debug
VCS:            git:https://github.com/debug-js/debug.git
#!RemoteAsset:  sha256:f4bcbb72c21b730a9772b9878ef7a9c22f50f74f1c1af1552929e96286d2af30
Source0:        https://registry.npmjs.org/debug/-/debug-4.4.3.tgz
Provides:       npm(debug) = 4.4.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(ms) = 2.1.3
Requires:       npm(ms) = 2.1.3

%description
Lightweight debugging utility for Node.js and the browser

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/debug-4.4.3/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/debug-4.4.3/node_modules
ln -s %{_prefix}/lib/node_modules/ms-2.1.3 %{buildroot}%{_prefix}/lib/node_modules/debug-4.4.3/node_modules/ms

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/debug-4.4.3/package.json

%files
%{_prefix}/lib/node_modules/debug-4.4.3

%changelog
%autochangelog
