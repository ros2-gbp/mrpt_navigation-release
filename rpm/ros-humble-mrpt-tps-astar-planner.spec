%bcond_without tests
%bcond_without weak_deps

%global __os_install_post %(echo '%{__os_install_post}' | sed -e 's!/usr/lib[^[:space:]]*/brp-python-bytecompile[[:space:]].*$!!g')
%global __provides_exclude_from ^/opt/ros/humble/.*$
%global __requires_exclude_from ^/opt/ros/humble/.*$

%global __cmake_in_source_build 1

Name:           ros-humble-mrpt-tps-astar-planner
Version:        2.10.1
Release:        1%{?dist}%{?release_suffix}
Summary:        ROS mrpt_tps_astar_planner package

License:        BSD-3-Clause
URL:            https://github.com/mrpt-ros-pkg/mrpt_navigation
Source0:        %{name}-%{version}.tar.gz

Requires:       ros-humble-ament-cmake-lint-cmake
Requires:       ros-humble-ament-cmake-xmllint
Requires:       ros-humble-ament-lint-auto
Requires:       ros-humble-geometry-msgs
Requires:       ros-humble-mrpt-containers
Requires:       ros-humble-mrpt-gui
Requires:       ros-humble-mrpt-kinematics
Requires:       ros-humble-mrpt-libros-bridge
Requires:       ros-humble-mrpt-maps
Requires:       ros-humble-mrpt-math
Requires:       ros-humble-mrpt-msgs
Requires:       ros-humble-mrpt-nav
Requires:       ros-humble-mrpt-nav-interfaces
Requires:       ros-humble-mrpt-opengl
Requires:       ros-humble-mrpt-path-planning-apps
Requires:       ros-humble-mrpt-path-planning-core >= 2.1.0
Requires:       ros-humble-mrpt-system
Requires:       ros-humble-mrpt-viz
Requires:       ros-humble-nav-msgs
Requires:       ros-humble-rclcpp
Requires:       ros-humble-rclcpp-action
Requires:       ros-humble-rclcpp-components
Requires:       ros-humble-sensor-msgs
Requires:       ros-humble-tf2
Requires:       ros-humble-tf2-geometry-msgs
Requires:       ros-humble-tf2-ros
Requires:       ros-humble-visualization-msgs
Requires:       ros-humble-ros-workspace
BuildRequires:  ros-humble-ament-cmake
BuildRequires:  ros-humble-ament-cmake-lint-cmake
BuildRequires:  ros-humble-ament-cmake-xmllint
BuildRequires:  ros-humble-ament-lint-auto
BuildRequires:  ros-humble-geometry-msgs
BuildRequires:  ros-humble-mrpt-containers
BuildRequires:  ros-humble-mrpt-gui
BuildRequires:  ros-humble-mrpt-kinematics
BuildRequires:  ros-humble-mrpt-libros-bridge
BuildRequires:  ros-humble-mrpt-maps
BuildRequires:  ros-humble-mrpt-math
BuildRequires:  ros-humble-mrpt-msgs
BuildRequires:  ros-humble-mrpt-nav
BuildRequires:  ros-humble-mrpt-nav-interfaces
BuildRequires:  ros-humble-mrpt-opengl
BuildRequires:  ros-humble-mrpt-path-planning-apps
BuildRequires:  ros-humble-mrpt-path-planning-core >= 2.1.0
BuildRequires:  ros-humble-mrpt-system
BuildRequires:  ros-humble-mrpt-viz
BuildRequires:  ros-humble-nav-msgs
BuildRequires:  ros-humble-rclcpp
BuildRequires:  ros-humble-rclcpp-action
BuildRequires:  ros-humble-rclcpp-components
BuildRequires:  ros-humble-sensor-msgs
BuildRequires:  ros-humble-tf2
BuildRequires:  ros-humble-tf2-geometry-msgs
BuildRequires:  ros-humble-tf2-ros
BuildRequires:  ros-humble-visualization-msgs
BuildRequires:  ros-humble-ros-workspace
Provides:       %{name}-devel = %{version}-%{release}
Provides:       %{name}-doc = %{version}-%{release}
Provides:       %{name}-runtime = %{version}-%{release}

%if 0%{?with_tests}
BuildRequires:  ros-humble-ament-cmake-gtest
%endif

%description
ROS Path Planner with A* in TP-Space Engine

%prep
%autosetup -p1

%build
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
mkdir -p .obj-%{_target_platform} && cd .obj-%{_target_platform}
%cmake3 \
    -UINCLUDE_INSTALL_DIR \
    -ULIB_INSTALL_DIR \
    -USYSCONF_INSTALL_DIR \
    -USHARE_INSTALL_PREFIX \
    -ULIB_SUFFIX \
    -DCMAKE_INSTALL_PREFIX="/opt/ros/humble" \
    -DAMENT_PREFIX_PATH="/opt/ros/humble" \
    -DCMAKE_PREFIX_PATH="/opt/ros/humble" \
    -DSETUPTOOLS_DEB_LAYOUT=OFF \
%if !0%{?with_tests}
    -DBUILD_TESTING=OFF \
%endif
    ..

%make_build

%install
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
%make_install -C .obj-%{_target_platform}

%if 0%{?with_tests}
%check
# Look for a Makefile target with a name indicating that it runs tests
TEST_TARGET=$(%__make -qp -C .obj-%{_target_platform} | sed "s/^\(test\|check\):.*/\\1/;t f;d;:f;q0")
if [ -n "$TEST_TARGET" ]; then
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
CTEST_OUTPUT_ON_FAILURE=1 \
    %make_build -C .obj-%{_target_platform} $TEST_TARGET || echo "RPM TESTS FAILED"
else echo "RPM TESTS SKIPPED"; fi
%endif

%files
/opt/ros/humble

%changelog
* Sun Dec 20 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.10.1-1
- Autogenerated by Bloom

* Fri Dec 11 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.10.0-1
- Autogenerated by Bloom

* Sat Nov 14 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.9.0-1
- Autogenerated by Bloom

* Sun Nov 01 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.8.0-1
- Autogenerated by Bloom

* Thu Oct 29 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.7.0-1
- Autogenerated by Bloom

* Thu Oct 01 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.6.0-1
- Autogenerated by Bloom

* Mon May 11 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.5.0-1
- Autogenerated by Bloom

* Sun Apr 19 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.4.0-1
- Autogenerated by Bloom

* Thu Apr 02 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.3.1-1
- Autogenerated by Bloom

* Sun Oct 26 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.3.0-1
- Autogenerated by Bloom

* Tue Jul 22 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.2.3-1
- Autogenerated by Bloom

* Sat Oct 12 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.2.1-1
- Autogenerated by Bloom

* Wed Sep 25 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.2.0-1
- Autogenerated by Bloom

* Wed Sep 25 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.1.1-2
- Autogenerated by Bloom

* Mon Sep 02 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.1.1-1
- Autogenerated by Bloom

* Thu Aug 08 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.1.0-1
- Autogenerated by Bloom

