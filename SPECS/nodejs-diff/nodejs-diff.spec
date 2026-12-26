# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-diff
Version:        9.0.0
Release:        %autorelease
Summary:        A JavaScript text diff implementation.
License:        BSD-3-Clause
URL:            https://github.com/kpdecker/jsdiff
VCS:            git:https://github.com/kpdecker/jsdiff.git
#!RemoteAsset:  sha256:d9620856f9db20b293f9034a249ec9971f4d9fecc3190477d23b3d819f9a6e57
Source0:        https://registry.npmjs.org/diff/-/diff-9.0.0.tgz
Provides:       npm(diff) = 9.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A JavaScript text diff implementation.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/diff/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/diff/package.json

%files
%{_prefix}/lib/node_modules/diff

%changelog
%autochangelog
