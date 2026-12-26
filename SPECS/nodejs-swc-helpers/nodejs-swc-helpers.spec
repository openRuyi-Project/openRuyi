# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-swc-helpers
Version:        0.5.24
Release:        %autorelease
Summary:        External helpers for the swc project.
License:        Apache-2.0
URL:            https://github.com/swc-project/swc
VCS:            git:https://github.com/swc-project/swc.git
#!RemoteAsset:  sha256:938f32c3fbb646cd39c2e35fd880a0f2b035b344fbf80ab1f5380a63c999c079
Source0:        https://registry.npmjs.org/@swc/helpers/-/helpers-0.5.24.tgz
Provides:       npm(@swc/helpers) = 0.5.24
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
External helpers for the swc project.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@swc
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@swc/helpers/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@swc/helpers/package.json

%files
%{_prefix}/lib/node_modules/@swc/helpers

%changelog
%autochangelog
