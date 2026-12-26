# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-minizlib
Version:        3.1.0
Release:        %autorelease
Summary:        A small fast zlib stream built on [minipass](http://npm.im/minipass) and Node.js's zlib binding.
License:        MIT
URL:            https://github.com/isaacs/minizlib
VCS:            git:https://github.com/isaacs/minizlib.git
#!RemoteAsset:  sha256:e131ce4a8e384a883f87186ad76b22e7e8e7250a8a5f8782cab86f32086dade5
Source0:        https://registry.npmjs.org/minizlib/-/minizlib-3.1.0.tgz
Provides:       npm(minizlib) = 3.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(minipass) = 7.1.3
Requires:       npm(minipass) = 7.1.3

%description
A small fast zlib stream built on [minipass](http://npm.im/minipass) and Node.js's zlib binding.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/minizlib/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/minizlib/package.json

%files
%{_prefix}/lib/node_modules/minizlib

%changelog
%autochangelog
