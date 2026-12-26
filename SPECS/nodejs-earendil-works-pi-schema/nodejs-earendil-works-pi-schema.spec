# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-earendil-works-pi-schema
Version:        1.11.0
Release:        %autorelease
Summary:        JSON Schema validation without eval: drafts 2020-12 and 7, compiled into plain closures
License:        MIT
URL:            https://github.com/earendil-works/pi
VCS:            git:https://github.com/earendil-works/pi.git
#!RemoteAsset:  sha256:057f012d92617451a77c757fbc0ef7639bc322f7f810b8c54c73d96303d353b0
Source0:        https://registry.npmjs.org/@earendil-works/pi-schema/-/pi-schema-1.11.0.tgz
Provides:       npm(@earendil-works/pi-schema) = 1.11.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
JSON Schema validation without eval: drafts 2020-12 and 7, compiled into plain closures

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-schema/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-schema/package.json

%files
%{_prefix}/lib/node_modules/@earendil-works/pi-schema

%changelog
%autochangelog
