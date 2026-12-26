# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-slots
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Slot registry pure core: typed ordinary Slots and reusable Component Factories, derived props, Store seats, and renderer installation
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:2bd9acf7fb00aa5f58f69b7327ab4b2cd412845ebb70c03608594dda74272756
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-slots/-/dsh-client-ui-slots-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-slots) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Slot registry pure core: typed ordinary Slots and reusable Component Factories, derived props, Store seats, and renderer installation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-slots/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-slots/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-slots

%changelog
%autochangelog
