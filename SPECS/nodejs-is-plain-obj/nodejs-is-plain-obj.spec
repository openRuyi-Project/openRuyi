# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-is-plain-obj
Version:        4.1.0
Release:        %autorelease
Summary:        Check if a value is a plain object
License:        MIT
URL:            sindresorhus/is-plain-obj
VCS:            git:sindresorhus/is-plain-obj.git
#!RemoteAsset:  sha256:66a967f611c4806cb97d3b7116a02850a9ccdc4098e9e37e10aeac54bf9cacef
Source0:        https://registry.npmjs.org/is-plain-obj/-/is-plain-obj-4.1.0.tgz
Provides:       npm(is-plain-obj) = 4.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Check if a value is a plain object

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/is-plain-obj/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/is-plain-obj/package.json

%files
%{_prefix}/lib/node_modules/is-plain-obj

%changelog
%autochangelog
