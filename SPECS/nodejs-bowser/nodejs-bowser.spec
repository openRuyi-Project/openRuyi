# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-bowser
Version:        2.15.1
Release:        %autorelease
Summary:        Lightweight browser detector
License:        MIT
URL:            https://github.com/bowser-js/bowser
VCS:            git:https://github.com/bowser-js/bowser.git
#!RemoteAsset:  sha256:28f64000b9c2ce1c80433c7b87359f1d6df1601973d7c4b27fbb731c395147d7
Source0:        https://registry.npmjs.org/bowser/-/bowser-2.15.1.tgz
Provides:       npm(bowser) = 2.15.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Lightweight browser detector

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/bowser/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/bowser/package.json

%files
%{_prefix}/lib/node_modules/bowser

%changelog
%autochangelog
