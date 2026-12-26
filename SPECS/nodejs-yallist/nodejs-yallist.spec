# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-yallist
Version:        5.0.0
Release:        %autorelease
Summary:        Yet Another Linked List
License:        BlueOak-1.0.0
URL:            https://github.com/isaacs/yallist
VCS:            git:https://github.com/isaacs/yallist.git
#!RemoteAsset:  sha256:088be4e60f770100379476c48f43fd4234b1552d9f7570e05c39f886668aeb56
Source0:        https://registry.npmjs.org/yallist/-/yallist-5.0.0.tgz
Provides:       npm(yallist) = 5.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Yet Another Linked List

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/yallist/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/yallist/package.json

%files
%{_prefix}/lib/node_modules/yallist

%changelog
%autochangelog
