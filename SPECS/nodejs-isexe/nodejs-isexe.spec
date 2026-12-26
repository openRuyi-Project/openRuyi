# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-isexe
Version:        2.0.0
Release:        %autorelease
Summary:        Minimal module to check if a file is executable.
License:        ISC
URL:            https://github.com/isaacs/isexe
VCS:            git:https://github.com/isaacs/isexe.git
#!RemoteAsset:  sha256:cca8aabf0289c83be338e655898b203b53497ef8555b4ab006a728e6639ec33b
Source0:        https://registry.npmjs.org/isexe/-/isexe-2.0.0.tgz
Provides:       npm(isexe) = 2.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Minimal module to check if a file is executable.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/isexe/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/isexe/package.json

%files
%{_prefix}/lib/node_modules/isexe

%changelog
%autochangelog
