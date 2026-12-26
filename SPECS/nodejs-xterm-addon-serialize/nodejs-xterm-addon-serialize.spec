# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-xterm-addon-serialize
Version:        0.14.0
Release:        %autorelease
Summary:        @xterm/addon-serialize
License:        MIT
URL:            https://github.com/xtermjs/xterm.js/tree/master/addons/addon-serialize
VCS:            git:https://github.com/xtermjs/xterm.js/tree/master/addons/addon-serialize.git
#!RemoteAsset:  sha256:5094903b994e27b767e5f7a14d00bb13f04c12a6c77dfd9c81850d8e261ce79f
Source0:        https://registry.npmjs.org/@xterm/addon-serialize/-/addon-serialize-0.14.0.tgz
Provides:       npm(@xterm/addon-serialize) = 0.14.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
@xterm/addon-serialize

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@xterm
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@xterm/addon-serialize/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@xterm/addon-serialize/package.json

%files
%{_prefix}/lib/node_modules/@xterm/addon-serialize

%changelog
%autochangelog
