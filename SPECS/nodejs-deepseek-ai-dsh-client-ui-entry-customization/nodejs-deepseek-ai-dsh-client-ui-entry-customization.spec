# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-entry-customization
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Customize plugin entries in the left sidebar, conversation views, and right sidebar, and quickly create new plugins.
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7bfe4e6f78046f9ebfbf61d68a603747946588df1ed5c207e74b02db8226b74f
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-entry-customization/-/dsh-client-ui-entry-customization-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-entry-customization) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Customize plugin entries in the left sidebar, conversation views, and right sidebar, and quickly create new plugins.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-entry-customization/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-entry-customization/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-entry-customization

%changelog
%autochangelog
