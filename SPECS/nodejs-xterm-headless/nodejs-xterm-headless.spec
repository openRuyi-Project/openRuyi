# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-xterm-headless
Version:        6.0.0
Release:        %autorelease
Summary:        A headless terminal component that runs in Node.js
License:        MIT
URL:            https://github.com/xtermjs/xterm.js
VCS:            git:https://github.com/xtermjs/xterm.js.git
#!RemoteAsset:  sha256:84a0dc92f8f5e654cee060082574785e492df845324b996e663d6239c691d9cc
Source0:        https://registry.npmjs.org/@xterm/headless/-/headless-6.0.0.tgz
Provides:       npm(@xterm/headless) = 6.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A headless terminal component that runs in Node.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@xterm
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@xterm/headless/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@xterm/headless/package.json

%files
%{_prefix}/lib/node_modules/@xterm/headless

%changelog
%autochangelog
