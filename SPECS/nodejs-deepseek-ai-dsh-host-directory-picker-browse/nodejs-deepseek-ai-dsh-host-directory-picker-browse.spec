# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-directory-picker-browse
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        In-app browsing backend of the directory-picker seam (listing/creation primitives over the host filesystem)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:cc1ed1e28d5cc519360aa97e3e968570838011aab4199677ada1d801ec5dceae
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-directory-picker-browse/-/dsh-host-directory-picker-browse-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-directory-picker-browse) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-host-directory-picker) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-host-directory-picker) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
In-app browsing backend of the directory-picker seam (listing/creation primitives over the host filesystem)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-browse/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-browse/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-browse

%changelog
%autochangelog
