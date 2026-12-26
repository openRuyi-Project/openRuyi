# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-babel-code-frame
Version:        7.29.20
Release:        %autorelease
Summary:        Generate errors that contain a code frame that point to source locations.
License:        MIT
URL:            https://github.com/babel/babel
VCS:            git:https://github.com/babel/babel.git
#!RemoteAsset:  sha256:b9df4fd2cb89b33bfa06351513c9fdcadade1deb949a41a517cbad7e98c01371
Source0:        https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.20.tgz
Provides:       npm(@babel/code-frame) = 7.29.20
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@babel/helper-validator-identifier) = 7.29.20
BuildRequires:  npm(js-tokens) = 4.0.0
BuildRequires:  npm(picocolors) = 1.1.1
Requires:       npm(@babel/helper-validator-identifier) = 7.29.20
Requires:       npm(js-tokens) = 4.0.0
Requires:       npm(picocolors) = 1.1.1

%description
Generate errors that contain a code frame that point to source locations.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@babel
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@babel/code-frame/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@babel/code-frame/package.json

%files
%{_prefix}/lib/node_modules/@babel/code-frame

%changelog
%autochangelog
