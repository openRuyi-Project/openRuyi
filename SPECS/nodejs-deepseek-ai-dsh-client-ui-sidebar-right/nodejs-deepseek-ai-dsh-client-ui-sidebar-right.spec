# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-sidebar-right
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Right Sidebar: the docking surface's session-bound state, its panel and header expand control, and the navigation service over it
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:648efcdc909ce09f46306fb950297a0625e217ad9bd0697e5660c5488610100e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-sidebar-right/-/dsh-client-ui-sidebar-right-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-sidebar-right) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Right Sidebar: the docking surface's session-bound state, its panel and header expand control, and the navigation service over it

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-sidebar-right/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-sidebar-right/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-sidebar-right

%changelog
%autochangelog
