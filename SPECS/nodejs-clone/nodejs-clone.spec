# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-clone
Version:        2.1.2
Release:        %autorelease
Summary:        deep cloning of objects and arrays
License:        MIT
URL:            https://github.com/pvorb/node-clone
VCS:            git:https://github.com/pvorb/node-clone.git
#!RemoteAsset:  sha256:0807892a788fe86ec2d2d48c826cb3cf6abdaf94521dfe5f12e0e204addb86e2
Source0:        https://registry.npmjs.org/clone/-/clone-2.1.2.tgz
Provides:       npm(clone) = 2.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
deep cloning of objects and arrays

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/clone/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/clone/package.json

%files
%{_prefix}/lib/node_modules/clone

%changelog
%autochangelog
